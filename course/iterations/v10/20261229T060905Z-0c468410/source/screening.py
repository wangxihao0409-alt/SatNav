"""Targeted query menus, extractive snippets, and an independent overlap checklist."""
import re

QUERIES = {
    "geometry": ["winding number Lipschitz", "winding number adaptive sampling", "homotopy trajectory simplification"],
    "telemetry": ["UAV selective retransmission", "drone flight log retrieval", "telemetry missing data recovery"],
    "combined": ["winding number robot trajectory", "homotopy trajectory uncertainty", "adaptive sampling trajectory uncertainty"],
}
# Human-coded from the cited material, never supplied as model labels.
EXPECTED = {"B04":"adaptive_winding", "W18":"multiple_targets",
            "CN114095130B":"log_retrieval", "CN120913292A":"log_retrieval",
            **dict.fromkeys(["R18","E13","H12","CN112180955B","CN113112640A","CN111781954A"],"other")}
FEATURES = ["可达椭圆筛段","按需取样求绕数","多目标绕数","按需调历史或缺包数据","绕数触发机载补读"]
COVERAGE = {"B04":(0,1),"W18":(2,), "CN114095130B":(3,), "CN120913292A":(3,)}


def menu(previous=None):
    return {k:[q for q in options if q != (previous or {}).get(k)] for k,options in QUERIES.items()}


def snippets(text):
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+",text) if s.strip()]
    return [s[:240] for s in sentences[:6]]


def matches(predictions):
    return sum(predictions.get(code,{}).get("category")==label for code,label in EXPECTED.items())


def matrix(records,predictions):
    lines=["## 分项反证（人工核读，独立于模型）","",
           "✓ 表示所列章节或权项有相应内容，空格表示在核读范围内未确认。各行独立看待，不能把多项来源合并成单篇披露。","",
           "材料 | "+" | ".join(FEATURES)+" | 模型与人工主类一致",
           "|".join(["---"]*(len(FEATURES)+2))]
    for code,_,url,section,_,_ in records:
        cells=["✓" if i in COVERAGE.get(code,()) else " " for i in range(len(FEATURES))]
        correct=predictions[code]["category"]==EXPECTED.get(code)
        lines.append(f"[{code}]({url}) {section} | "+" | ".join(cells)+" | "+("是" if correct else "待核"))
    lines+=["",f"固定笔记集主类一致 {matches(predictions)}/{len(EXPECTED)}。这是开发集自检，不能外推检索召回率。",
            "B04 足以推翻宽泛的核心算法首创说法。最后一列技术特征仍需单独检索和验证，不能由空格推断新颖性。",""]
    return lines
