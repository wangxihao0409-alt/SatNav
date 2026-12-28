"""Bounded public patent search and claim-level evidence. No legal conclusions."""
import json
import re
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode
import requests

if __package__:
    from .archive_run import start, dump
    from .research import plain, safe, load
else:
    from archive_run import start, dump
    from research import plain, safe, load

HOST = "https://patents.google.com"
QUERIES = (
    '("unmanned aerial vehicle") ("flight data") ("retransmission")',
    '("trajectory") ("winding number") ("robot")',
    '("trajectory") ("error ellipse") ("adaptive sampling")',
    '无人机 航迹 数据 补传',
)
TERMS = {
    "绕向": r"winding number|clockwise|counterclockwise|circumnavigat\w*|绕数|逆时针|顺时针|环绕",
    "不确定性": r"error ellipse|position uncertainty|bounded error|positioning error|误差椭圆|定位误差|不确定性",
    "缺测": r"missing (?:data|packets?|samples?)|packet loss|lost (?:data|packets?)|丢失数据包|缺失|丢帧|丢包",
    "补查": r"retransmi\w+|adaptive sampling|reinspection|re-inspection|补传|重传|复查|复检|自适应采样",
    "中点": r"midpoint|mid-point|bisection|中点|二分",
}
ID = re.compile(r"[A-Z]{2}[A-Z0-9]{4,19}")


class Claims(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = {}
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        if tag != "div":
            return
        a = dict(attrs)
        if self.depth:
            self.depth += 1
        elif "claim" in a.get("class","").split() and a.get("num","").isdigit():
            self.n = int(a["num"])
            self.parts.setdefault(self.n, [])
            self.depth = 1

    def handle_endtag(self, tag):
        if tag == "div" and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if self.depth:
            self.parts[self.n].append(data.strip())


def analyze(page):
    parser = Claims()
    parser.feed(page)
    rows = []
    for number, chunks in parser.parts.items():
        body = " ".join(chunks)
        if not body.strip():
            continue
        hits = {k:m[0] for k,pattern in TERMS.items() if (m:=re.search(pattern,body,re.I))}
        rows.append(dict(number=number, hits=hits))
    return rows


def discover(query, limit):
    params = {"url":urlencode({"q":query,"num":10}),"exp":""}
    r = requests.get(HOST+"/xhr/query",params=params,timeout=(5,16))
    r.raise_for_status()
    out = []
    for cluster in r.json()["results"]["cluster"]:
        for row in cluster.get("result",[]):
            p = row.get("patent",{})
            number = p.get("publication_number","")
            if ID.fullmatch(number):
                out.append(dict(number=number,title=plain(p.get("title")),
                                published=p.get("publication_date"),priority=p.get("priority_date"),
                                lang="zh" if number.startswith("CN") else "en"))
    return out[:limit]


def inspect(entry):
    number = entry["number"]
    lang = entry["lang"]
    if not ID.fullmatch(number) or lang not in ("en","zh"):
        raise ValueError("Invalid publication number or language")
    url = f"{HOST}/patent/{number}/{lang}"
    r = requests.get(url,timeout=(5,18))
    r.raise_for_status()
    return analyze(r.content.decode("utf8",errors="replace"))


def error(exc):
    return str(getattr(getattr(exc,"response",None),"status_code",None) or type(exc).__name__)


def run(out, query=None, limit=2):
    if not 1 <= limit <= 5:
        raise ValueError("Use 1–5 results per patent query")
    queries = [query] if query else list(QUERIES)
    folder = start(out,dict(version=5,mode="patents",queries=queries,limit=limit))
    papers = {}
    events = []
    exceptions = (ValueError,KeyError,IndexError,TypeError,AttributeError,requests.RequestException)
    for n,q in enumerate(queries,1):
        event = dict(query=q,results=[])
        try:
            event["results"] = discover(q,limit)
            for p in event["results"]:
                current = papers.setdefault(p["number"],dict(p,queries=[]))
                current["queries"].append(n)
        except exceptions as exc:
            event["error"] = error(exc)
        dump(folder/f"query-{n}.json",event)
        events.append(event)
        print(n,len(event["results"]),event.get("error","ok"),flush=True)
        time.sleep(1)
    for number,title,lang,*_ in load("patents.json"):
        papers.setdefault(number,dict(number=number,title=title,lang=lang,queries=[]))["seed"] = True
    for p in papers.values():
        try:
            p["claims"] = inspect(p)
            if not p["claims"]:
                p["error"] = "no_parseable_claims"
        except exceptions as exc:
            p["error"] = error(exc)
        dump(folder/(p["number"]+".json"),p)
        print(p["number"],len(p.get("claims",[])),p.get("error","ok"),flush=True)
        time.sleep(1)
    dump(folder/"patent-audit.json",dict(events=events,publications=list(papers.values())))
    (folder/"review.md").write_text(report(events,list(papers.values())),encoding="utf8")
    print(folder/"review.md")
    return folder


def report(events,papers):
    total=sum(len(p.get("claims",[])) for p in papers)
    ok=sum(bool(p.get("claims")) for p in papers)
    lines=["# 专利检索与权项线索","",
           f"按公开号去重后共 {len(papers)} 件，其中在线发现 {sum(bool(p['queries']) for p in papers)} 件（可与种子重合）。"
           f"成功解析 {ok} 件的 {total} 项权利要求。未合并专利同族。","","## 查询记录",""]
    for n,e in enumerate(events,1):
        lines.append(f"- [Q{n}](query-{n}.json) {safe(e['query'])}，"+str(e.get("error",len(e["results"]))))
    lines+=["","## 逐项定位","","每行按同一权项内的特征数排序。不同权项不拼接，未展开从属引用。"
            "仅筛选命中词，不能据此认定完整披露或法律状态。失败项必须另查。","",
            "公开号 | 来源 | 公开日 | 解析项数 | 最多命中特征的同一权项","---|---|---|---:|---"]
    def best(p):
        return max(p.get("claims",[]),key=lambda c:len(c["hits"]),default=None)
    for p in sorted(papers,key=lambda p:-len((best(p) or {"hits":{}})["hits"])):
        number=p["number"]
        c=best(p)
        src=" ".join(f"Q{n}" for n in p["queries"])+(" 种子" if p.get("seed") else "")
        note="解析失败 "+p.get("error","")
        if c:
            note=("第 "+str(c["number"])+" 项，"+"、".join(k+"="+safe(v) for k,v in c["hits"].items())
                  if c["hits"] else "未命中设定术语，需核查同义词")
        url=f"{HOST}/patent/{number}/{p['lang']}#claims"
        lines.append(f"[{number}]({url}) {safe(p['title'])} | {src} | {p.get('published') or '待查'} | "
                     f"[{len(p.get('claims',[]))}]({number}.json) | {note}")
    lines+=["","核查顺序为原权项、所引用权项、说明书与同族。重点检查何种不确定性会触发哪一次日志请求，以及停止条件。"
            "未命中、缺少权项和检索失败均不证明新颖性。"]
    return "\n".join(lines)
