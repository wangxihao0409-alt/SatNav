"""Replay a local Qwen audit. Never count reviewed seeds as new discoveries."""
import json
import re
from pathlib import Path
if __package__:
    from . import screening, research
    from .archive_run import start, dump
else:
    import screening, research
    from archive_run import start, dump


def normalized(s):
    return " ".join(re.findall(r"\w+",s.casefold()))


def citation_title(title):
    # Our English notes sometimes include a surname prefix and publication year.
    title=re.sub(r"^[A-Z][a-z]+(?: & [A-Z][a-z]+)?, (?=[A-Z])","",title)
    return re.sub(r" \((?:19|20)\d\d\)$","",title)


def priority(rows,notes):
    # Exact normalized titles only. Title agreement is a lead, not an identity proof.
    known={normalized(t):code for code,title,*_ in notes for t in (title,citation_title(title))}
    out=[]
    for i,row in enumerate(rows,1):
        title=normalized(row["title"])
        text=" ".join([title,row.get("excerpt",""),*row["matches"].values()]).lower()
        reason=""
        if "winding number" in text and re.search(r"lipschitz|adaptive sampl|oracle|black.box",text):
            reason="绕数与自适应取样或函数界同现"
        elif re.search(r"existence of loops|loop verification",text) and row["domain"]:
            reason="机器人回路存在性"
        elif re.search(r"retransmi|log retrieval",text) and row["domain"]:
            reason="回传或日志调取"
        seed=known.get(title)
        out.append(dict(previous=i,seed=seed,reason=reason or "原始排序",url=row["url"],title=row["title"],
                        priority=0 if seed else 1 if reason else 2))
    return sorted(out,key=lambda x:(x["priority"],x["previous"]))


def conflicts(live,rows):
    result=[]
    for tag in live:
        row=rows[tag["rank"]-1]
        if row["url"]!=tag["url"]:
            raise ValueError("Mismatched online screening evidence")
        words=(row["title"]+" "+row.get("excerpt","")).lower()
        if tag["category"]=="adaptive_winding" and not (
                "winding" in words and re.search(r"adapt|sampl|quer|interval",words)):
            result.append(tag["rank"])
    return result


def write(folder,audit,notes,live):
    rows=audit["records"]
    ordered=priority(rows,notes)
    mismatches=[k for k,v in screening.EXPECTED.items() if audit["predictions"][k]["category"]!=v]
    unsupported=conflicts(live,rows)
    dump(folder/"priority.json",dict(queue=ordered,disagree=mismatches,unsupported=unsupported))
    lines=["# 反证优先复核","","## 先查看已核资料","",
           "优先检查 [Baran §3.3](https://erikdemaine.org/theses/ibaran.pdf#page=35)。"
           "该文已按可达椭圆决定是否增加采样以确定绕数。不能把这一机制作为首创点。","",
           "模型与笔记人工主类不一致的编号为 "+("、".join(mismatches) or "无")+"。"
           "逐条见下表。标为 other 的记录也要保留。","",
           "材料 | 模型判断 | 人工主类 | 核对理由","---|---|---|---"]
    for k,_,url,section,_,note in notes:
        if k in mismatches:
            lines.append(f"[{k}]({url}) {section} | {audit['predictions'][k]['category']} | {screening.EXPECTED[k]} | {note}")
    if not rows:
        lines+=["","本次无在线记录。请检查是否启用了联网及各来源响应。"]
    else:
        lines+=["","## 在线候选与已核材料交叉核对","",
                f"本轮共 {len(rows)} 条，按规范化题名匹配到 {sum(bool(x['seed']) for x in ordered)} 条已核线索。"
                "已核题名置顶，其次按摘要命中词、标题和短片段筛查跨领域机制，其余保留原顺序。"
                "置顶使用了已知资料，不能据此评估未知文献召回率。题名相同仍需核查版本。","",
                "模型把原始序号 "+("、".join(map(str,unsupported)) or "（无）")+
                " 归为自适应绕数，但可见文本没有同时出现绕数与采样依据。暂缓采用这些标签，需读原文。","",
                "复核顺序 | 原序号 | 题名 | 已核题名 | 机制线索","---|---|---|---|---"]
        for n,x in enumerate(ordered,1):
            lines.append(f"{n} | {x['previous']} | [{research.safe(x['title'])}]({research.quote(x['url'],safe=':/.')}) | "
                         f"{x['seed'] or '—'} | {x['reason']}")
    (folder/"crosscheck.md").write_text("\n".join(lines)+"\n",encoding="utf8")


def replay(previous,out):
    previous=Path(previous)
    data={name:json.loads((previous/name).read_text(encoding="utf8"))
          for name in ("audit.json","evidence.json","screened.json")}
    folder=start(out,dict(version=10,mode="audit-llm",parent=previous.name))
    for name,value in data.items():
        dump(folder/name,value)
    write(folder,*data.values())
    print("See",folder/"crosscheck.md")
    return folder
