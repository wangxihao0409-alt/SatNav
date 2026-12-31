"""Recent UAV-VLN studies. Filter on arXiv first submission before any model call."""
from datetime import date, datetime, timezone, timedelta
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import requests
if __package__:
    from . import archive_run, local_llm, llm_agent, research
else:
    import archive_run, local_llm, llm_agent, research

HERE = Path(__file__).resolve().parent
CUTOFF = date(2026, 12, 31)
TOPICS = {
    "benchmark":"数据与任务",
    "spatial":"空间与方向",
    "progress":"进度与纠错",
    "motion":"运动与避障",
}


def since(end):
    try:
        return end.replace(year=end.year-1)+timedelta(days=1)
    except ValueError:  # Feb 29 follows Feb 28 of the previous year.
        return date(end.year-1,3,1)


def select(rows,end):
    indexed={}
    for r in rows:
        try:
            d=date.fromisoformat(r["v1"])
            key=r["id"]
            if (not since(end)<=d<=end or not re.fullmatch(r"\d{4}\.\d{4,5}",key)
                    or not r["title"].strip()):
                continue
        except (KeyError,ValueError,TypeError,AttributeError):
            continue
        indexed.setdefault(key,r)
    return sorted(indexed.values(),key=lambda r:(r["v1"],r["id"]))


def papers():
    return json.loads((HERE/"annual.json").read_text(encoding="utf8"))


def parse(xml,end):
    feed=ET.fromstring(xml)
    rows=[]
    for item in feed.findall("{*}entry"):
        def field(name):
            return " ".join((item.findtext("{*}"+name) or "").split())
        key=re.sub(r"v\d+$","",field("id").split("/")[-1])
        if key=="api" or field("title").lower()=="error":
            raise ValueError("arXiv API returned an error")
        rows.append(dict(id=key,v1=field("published")[:10],title=field("title"),
                         note=" ".join(field("summary").split()[:23])))
    return select(rows,end)


def fetch(end,limit,focus):
    query=('(abs:UAV OR abs:aerial OR abs:drone) AND (abs:"vision-language navigation" '
           'OR abs:"vision-and-language navigation" OR abs:VLN)')
    if focus:
        terms=re.findall(r"[A-Za-z0-9]+",focus)[:8]
        if not terms:
            raise ValueError("Use English keywords")
        query+=" AND ("+" OR ".join("abs:"+s for s in terms)+")"
    query+=f" AND submittedDate:[{since(end):%Y%m%d}0000 TO {end:%Y%m%d}2359]"
    params=dict(search_query=query,max_results=max(1,min(30,limit)),sortBy="submittedDate",sortOrder="descending")
    try:
        response=requests.get("https://export.arxiv.org/api/query",params=params,timeout=(6,25))
        response.raise_for_status()
        return parse(response.content,end),dict(query=query,status="ok")
    except (requests.RequestException,ValueError,ET.ParseError) as exc:
        return [],dict(query=query,status="failed",error=type(exc).__name__,
                       http=getattr(getattr(exc,"response",None),"status_code",None))


def cues(record):
    patterns={"benchmark":r"\b(?:dataset|benchmark\w*|paired trajectories|tasks)\b",
              "spatial":r"\b(?:spatial|direction\w*|landmarks?|map|north-up|viewpoint)\b",
              "progress":r"\b(?:backtrack\w*|termination|completion|evidence acquisition|progress|arrival)\b",
              "motion":r"\b(?:kinodynamic|clearance|collisions?|risk|action space|avoidance)\b"}
    words=record["title"]+" "+record["note"]
    return {k:match[0] for k,p in patterns.items() if (match:=re.search(p,words,re.I))}


def classify(client,folder,record):
    prompt=("Classify the contribution by the main research question, not the field. "
            "Example: Urban city data -> benchmark. Collision risk -> motion. "
            "Landmark memory -> spatial. Subtask termination -> progress. "
            "Title: "+record["title"]+"\nNote: "+record["note"]+
            "\nSelect one topic from benchmark, spatial, progress, motion.")
    try:
        result=llm_agent.infer(client,folder,"paper-"+record["id"].replace(".","-"),prompt,
                               dict(topic=list(TOPICS)),lambda a:a["topic"] in TOPICS)
        key=result["topic"]
        return TOPICS[key]
    except ValueError:
        return "待复核"


def run(out,online=False,model=False,download=False,limit=8,focus=None):
    end=datetime.now(timezone.utc).date()
    folder=archive_run.start(out,dict(version=11,mode="recent",first=since(end).isoformat(),
                                     last=end.isoformat(),online=online,
                                     model=local_llm.ALIAS if model else None))
    base=select(papers(),end)
    hits,event=fetch(end,limit,focus) if online else ([],dict(status="offline"))
    archive_run.dump(folder/"search.json",dict(event=event,hits=hits))
    rows=select(base+hits,end)
    archive_run.dump(folder/"input.json",rows)
    tags={}
    if model and rows:
        try:
            with local_llm.server(download) as client:
                for r in rows:
                    tags[r["id"]]=classify(client,folder,r)
        except Exception as exc:
            archive_run.dump(folder/"failure.json",dict(error=type(exc).__name__))
            raise
    archive_run.dump(folder/"tags.json",tags)
    status={"ok":f"在线返回 {len(hits)} 条符合日期的记录","offline":"未联网",
            "failed":"在线请求失败，仅列出本地核读材料，详见 search.json"}[event["status"]]
    lines=["# 无人机视觉语言导航近期论文筛选","",
           f"arXiv v1 日期范围为 {since(end)} 至 {end}（UTC）。{status}。本地 {len(base)} 条，按编号合并后 {len(rows)} 条。",
           "仅对入围记录做主题分类。本地输入为核读笔记，新候选使用摘要开头。模型标签供复核，未核读候选不自动写入综述。","",
           "| 首次提交 | 题名 | 来源 | 模型初筛 | 题名及笔记线索 | 复核 |","|---|---|---|---|---|---|"]
    for r in rows:
        source="核读集" if r in base else "在线候选"
        evidence={TOPICS[k]:v for k,v in cues(r).items()}
        label=tags.get(r['id'],'未调用')
        check=("待核" if label not in evidence else "有词面依据") if label!="未调用" else "未判断"
        hints="、".join(f"{k}（{v}）" for k,v in evidence.items())
        lines.append(f"| {r['v1']} | [{research.safe(r['title'])}](https://arxiv.org/abs/{r['id']}) "
                     f"| {source} | {label} | {hints} | {check} |")
    (folder/"review.md").write_text("\n".join(lines)+"\n",encoding="utf8")
    print(lines[2])
    return folder
