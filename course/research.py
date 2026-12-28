"""SatNav research assistant. Persist every decision and retrieval."""
import html
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote, quote_plus
import requests
if __package__:
    from .archive_run import start, dump
else:
    from archive_run import start, dump

ROOT=Path(__file__).resolve().parent
FEATURES={
    "绕向":(r"\bwinding numbers?\b|\bhomotop\w*|\bcircumnavigat\w*|绕数|绕向",
            "winding number homotopy trajectory"),
    "缺测":(r"space.time prisms?|potential path|trajectory (?:gaps?|uncertainty)|missing (?:gps|trajectory|samples?)|uncertain trajectories|缺测|轨迹缺失",
            "space time prism trajectory uncertainty"),
    "补查":(r"selective retransmission|retransmit\w*|adaptive (?:sampling|quer\w+)|on.demand retrieval|重传|补查|复查",
            "adaptive sampling trajectory reconstruction GPS"),
}
DOMAIN=r"\b(?:uavs?|drones?|aerial|trajectory|trajectories|robot\w*|navigation|gps|flight)\b|无人机|轨迹"
SOURCES=("OpenAlex","Crossref")


def plain(s):
    return " ".join(re.sub("<[^>]+>"," ",html.unescape(s or "")).split())


def safe(s):
    return re.sub(r"[\[\]<>|\x60*_\\]"," ",plain(s)).replace("!","！")


def item(title,url,body,year=None):
    title,body=plain(title),plain(body)
    raw=title+" "+body
    matches={k:m[0] for k,(pattern,_) in FEATURES.items() if (m:=re.search(pattern,raw,re.I))}
    return dict(title=title,url=url,year=year,matches=matches,domain=bool(re.search(DOMAIN,raw,re.I)),
                basis="标题与摘要" if body else "仅标题",sources=[])


def parse(source,data):
    if source=="OpenAlex":
        for x in data["results"]:
            if not x.get("title"):
                continue
            words=[(n,w) for w,positions in (x.get("abstract_inverted_index") or {}).items()
                   for n in positions]
            yield item(x["title"],x.get("doi") or x["id"],
                       " ".join(w for n,w in sorted(words)),x.get("publication_year"))
    else:
        for x in data["message"]["items"]:
            if x.get("title") and x.get("DOI"):
                year=x.get("published",{}).get("date-parts",[[None]])[0][0]
                yield item(x["title"][0],"https://doi.org/"+x["DOI"],x.get("abstract"),year)


def fetch(job):
    source,query,limit=job
    errors=[]
    for attempt in range(2):
        try:
            if source=="OpenAlex":
                url="https://api.openalex.org/works"
                params={"search":query,"per_page":limit,
                        "select":"id,doi,title,publication_year,abstract_inverted_index"}
            else:
                url="https://api.crossref.org/works"
                params={"query.bibliographic":query,"rows":limit,"select":"title,DOI,abstract,published"}
            r=requests.get(url,params=params,timeout=(5,13))
            r.raise_for_status()
            return dict(source=source,query=query,errors=errors,status="ok",hits=list(parse(source,r.json())))
        except (requests.RequestException,KeyError,IndexError,TypeError,ValueError,AttributeError) as exc:
            code=getattr(getattr(exc,"response",None),"status_code",None)
            errors.append(code or type(exc).__name__)
            if code and code<500 and code!=429:
                break
            if attempt==0:
                time.sleep(2)
    return dict(source=source,query=query,errors=errors,status="failed",hits=[])


def merge(records,row,source):
    key=row["url"].lower().rstrip("/")
    current=records.setdefault(key,{**row,"sources":[],"matches":dict(row["matches"])})
    current["matches"].update(row["matches"])
    if row["basis"]=="标题与摘要":
        current["basis"]=row["basis"]
    if source not in current["sources"]:
        current["sources"].append(source)


def rank(rows,goal):
    words=set(re.findall(r"\w{3,}",goal.lower()))
    def score(row):
        overlap=len(words.intersection(re.findall(r"\w{3,}",row["title"].lower())))
        return 4*len(row["matches"])+3*int(row["domain"])+overlap
    return sorted(rows,key=lambda row:(-score(row),row["url"]))


def counts(rows):
    return {key:sum(key in r["matches"] for r in rows if r["domain"] and r["sources"]!=["Seed"])
            for key in FEATURES}


def load(name):
    return json.loads((ROOT/name).read_text(encoding="utf8"))


def seed():
    papers={}
    for title,url,keywords,note in load("sources.json"):
        if "patents.google" not in url:
            x=item(title,url,keywords)
            x.update(basis="人工标签",note=note)
            merge(papers,x,"Seed")
    claims=[]
    for number,title,lang,section,summary,check in load("patents.json"):
        url=f"https://patents.google.com/patent/{number}/{lang}#claims"
        claims.append(dict(number=number,url=url,title=title,section=section,summary=summary,check=check))
    return papers,claims


def run(goal,online,out,propose,limit=8):
    if not goal.strip() or len(goal)>300 or not 1<=limit<=30:
        raise ValueError("Provide 1–300 characters and a limit between 1 and 30.")
    folder=start(out,dict(goal=goal,online=online,limit=limit,version=3))
    records,claims=seed()
    rounds=[]
    for n in (1,2):
        stats=counts(records.values())
        weak=min(stats,key=stats.get)
        if n==1:
            plan=[goal,"robot winding number coverage","UAV trajectory telemetry missing data"]
            reason="先查原问题、绕行覆盖及遥测缺失。"
        else:
            key=FEATURES[weak][1]
            plan=[key,goal+" "+key,"selective retransmission UAV telemetry trajectory"]
            reason=f"上一轮最少命中的是{weak}（{stats[weak]} 条，并列按特征顺序）。补查同义词和重传机制。"
        planner="rules"
        if online:
            planned=propose(goal,[stats,[r["title"] for r in rank(records.values(),goal)[:5]]],plan)
            if planned!=plan:
                planner="model"
                plan=planned
        rnd=dict(round=n,reason=reason,planner=planner,plan=plan,events=[])
        dump(folder/f"plan-{n}.json",dict(stats=stats,**rnd))
        if online:
            jobs=[(s,q,limit) for q in dict.fromkeys(plan) for s in SOURCES]
            with ThreadPoolExecutor(max_workers=2) as pool:
                for i,event in enumerate(pool.map(fetch,jobs),1):
                    before=len(records)
                    for r in event["hits"]:
                        merge(records,r,event["source"])
                    event["added"]=len(records)-before
                    event["file"]=f"round-{n}-query-{i}.json"
                    dump(folder/event["file"],event)
                    rnd["events"].append({k:v for k,v in event.items() if k!="hits"})
                    print(n,i,event["source"],event["status"],event["added"],flush=True)
        rnd["counts"]=counts(records.values())
        dump(folder/f"round-{n}.json",rnd)
        rounds.append(rnd)
    ranked=rank(records.values(),goal)
    dump(folder/"audit.json",dict(goal=goal,rounds=rounds,records=ranked,claims=claims))
    (folder/"review.md").write_text(markdown(goal,ranked,claims,rounds),encoding="utf8")
    print("Records including background:",len(ranked),"/ patents:",len(claims))
    print(folder/"review.md")
    return folder


def markdown(goal,rows,claims,rounds):
    papers=[x for x in rows if x["sources"]!=["Seed"]]
    complete=[x for x in papers if len(x["matches"])==len(FEATURES)]
    jobs=[j for rnd in rounds for j in rnd["events"]]
    successes=sum(j["status"]=="ok" for j in jobs)
    lines=["# SatNav 相关工作与反证清单","",safe(goal),"",
           f"在线文献 {len(papers)} 条，人工背景资料 {len(rows)-len(papers)} 条，专利权项笔记 {len(claims)} 条。",
           f"联网请求成功 {successes}/{len(jobs)} 组。按来源链接去重，未合并不同版本。",""]
    if not jobs:
        lines.append("离线模式仅载入种子和专利笔记，未执行在线检索。")
    elif not successes:
        lines.append("所有在线请求均失败。不能推断没有先前工作。")
    if papers:
        lines += [f"同条文献命中三组关键词的有 {len(complete)} 条。零命中也不能推断新颖性。",
                  "命中只用于排序。核读原文，检查词语是否描述同一方法，尤其要排除电机绕组等歧义。"]
    lines += ["","## 检索决策",""]
    for rnd in rounds:
        lines.extend([f"### 第 {rnd['round']} 轮","",rnd["reason"],"",
                      "来源 | 查询 | 结果 | 新增 | 异常（含已恢复）","---|---|---|---:|---"])
        for j in rnd["events"]:
            lines.append(f"{j['source']} | {safe(j['query'])} | {j['status']} | {j['added']} | {j['errors'] or '无'}")
        lines+=["","本轮后，与领域相关的在线记录中各特征命中数为 "+
                "、".join(f"{k} {v}" for k,v in rnd["counts"].items())+"。",""]
    lines+=["## 论文与背景资料","",
            "排序规则为每组特征 4 分，领域相关 3 分，标题与目标每个共同词 1 分。分数不代表专利性。",
            "","文献 | 年份 | 命中原词 | 依据 | 检索来源","---|---|---|---|---"]
    for r in rows:
        evidence="、".join(k+"="+safe(v) for k,v in r["matches"].items()) or "待人工判断"
        url=quote(r["url"],safe=":/.-_")
        lines.append(f"[{safe(r['title'])}]({url}) | {r['year'] or '—'} | {evidence} | {r['basis']} | {', '.join(r['sources'])}")
    lines+=["","## 专利反证表","",
            "以下是手工核读的指定权项或片段的摘要，随代码提供。脚本只生成补充检索链接，不自动抓取新专利。",
            "","公开号与权项 | 已公开内容 | 下一步核对","---|---|---"]
    for c in claims:
        lines.append(f"[{c['number']}]({c['url']}) {c['section']} | {c['summary']} | {c['check']}")
    lines+=["","## 下一步",""]
    for name,total in sorted(rounds[-1]["counts"].items(),key=lambda x:x[1]):
        q=FEATURES[name][1]+" UAV"
        lines.append(f"- {name}（命中 {total}） [Google Patents](https://patents.google.com/?q={quote_plus(q)})")
    for q in [goal,"无人机 航迹 丢帧 按需补传 绕行","无人机 巡检 不确定 复查 轨迹"]:
        lines.append(f"- [{safe(q)}](https://patents.google.com/?q={quote_plus(q)})")
    lines+=["","逐篇核对在先公开日期、技术条件及其因果关系。若单篇完整披露，撤回候选点。"
            "若能由多篇直接组合，记录创造性风险。对缺测组比较固定间隔、全量和按需补查。"]
    return "\n".join(lines)
