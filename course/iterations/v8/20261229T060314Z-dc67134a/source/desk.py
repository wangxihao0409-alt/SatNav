"""Generate a standalone local evidence review page from two archived runs."""
from pathlib import Path
from urllib.parse import urlsplit
import json
if __package__:
    from .archive_run import start,dump
else:
    from archive_run import start,dump

ROOT=Path(__file__).resolve().parent
PAPERS=ROOT/"iterations/v6/20261228T164043Z-fa08f22a"
PATENTS=ROOT/"iterations/v5/20261228T163949Z-ef320471"


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def build(papers,patents,notes):
    rows=[]
    for n,r in enumerate(papers,1):
        u=urlsplit(r["url"])
        if u.scheme!="https" or u.netloc not in ("doi.org","openalex.org"):
            raise ValueError("Unexpected paper URL")
        key=u.path.lstrip("/").lower()
        rows.append(dict(key=r["url"],title=r["title"],url=r["url"],kind="论文",
                         topic=r["facet"],rank=n,original=r["original"],semantic=r["semantic"],
                         checked=notes.get(key,""),info=f"融合 #{n}　原始 #{r['original']}　语义 #{r['semantic']}"))
    for r in patents:
        key=r["number"]
        if not key.isalnum() or r["lang"] not in ("zh","en"):
            raise ValueError("Unexpected publication")
        hits=[]
        for c in r.get("claims",[]):
            if c["hits"]:
                hits.append("第 "+str(c["number"])+" 项 "+ "、".join(c["hits"].values()))
        status="自动读取失败 "+r["error"] if r.get("error") else f"取得 {len(r['claims'])} 项"
        rows.append(dict(key=key,title=key+"  "+r["title"],kind="专利",checked=notes.get(key,""),
                         topic="需补查" if r.get("error") else "已解析",info=status+"　"+" / ".join(hits),
                         url=f"https://patents.google.com/patent/{key}/{r['lang']}#claims"))
    return rows


def run(out,papers=PAPERS,patents=PATENTS):
    rows=build(read(papers/"ranked.json"),read(patents/"patent-audit.json")["publications"],
               read(ROOT/"checked.json"))
    folder=start(out,dict(mode="desk",version=7,papers=papers.name,patents=patents.name))
    dump(folder/"input.json",rows)
    payload=json.dumps(rows,ensure_ascii=False).replace("<",r"\u003c")
    page=(ROOT/"desk.html").read_text(encoding="utf8").replace("__RECORDS__",payload)
    (folder/"review.html").write_text(page,encoding="utf8")
    print(folder/"review.html")
    return folder
