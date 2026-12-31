"""Generate the dated review from verified references and the reviewed synthesis."""
from pathlib import Path
import re
if __package__:
    from .annual import CUTOFF, papers, select
else:
    from annual import CUTOFF, papers, select

ROOT = Path(__file__).resolve().parent.parent


def generate():
    rows=papers()
    if select(rows,CUTOFF)!=rows:
        raise ValueError("Check submission dates, order and duplicate IDs")
    body=(ROOT/"course/annual_review.md").read_text(encoding="utf8").strip()
    sources=set(re.findall(r"https://arxiv.org/(?:abs|html)/([\d.]+)",body))
    if sources != {r["id"] for r in rows}:
        raise ValueError("Mismatch between citations and verified submissions")
    refs=[f"{i}. {r['author']} 等. [{r['title']}](https://arxiv.org/abs/{r['id']}). "
          f"arXiv:{r['id']}，首次提交于 {r['v1']}。" for i,r in enumerate(rows,1)]
    return body+"\n\n"+"\n".join(refs)+"\n"


def write():
    dest=ROOT/"相关进展综述.md"
    dest.write_text(generate(),encoding="utf8")
    print(dest.name)


def sync():
    write()
    report=ROOT/"report.md"
    (ROOT/"README.md").write_bytes(report.read_bytes())
    print("report.md -> README.md")
