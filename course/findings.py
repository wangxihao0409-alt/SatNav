"""Shared, reproducible evidence section for the course report and review."""
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parent.parent
V8 = "course/iterations/v8/20261229T060314Z-dc67134a"
V9 = "course/iterations/v9/20261229T060552Z-c03d101b"
FIRST = "course/iterations/v10/20261229T060905Z-0c468410"
V10 = "course/iterations/v10/20261229T060956Z-33dd618d"


def read(name):
    return json.loads((ROOT/name).read_text(encoding="utf8"))


def evidence():
    runs = [read(f"{d}/audit.json") for d in (V8,V9)]
    checks = read(f"{V10}/priority.json")
    found = next(i for i,row in enumerate(checks["queue"],1) if row["seed"]=="B04")
    old = checks["queue"][found-1]["previous"]
    rank = next(i for i,row in enumerate(read(f"{FIRST}/priority.json")["queue"],1) if row["previous"]==old)
    n = len(runs[1]["predictions"])
    rows = []
    for name,d,run in zip(["V8 自由生成","V9 限定选词"],[V8,V9],runs):
        calls=len(list((ROOT/d).glob("*.response.json")))
        good=sum(e["status"]=="ok" for e in run["events"])
        valid=sum(p["category"]!="unverified" for p in run["predictions"].values())
        rows.append(f"| [{name}]({d}/review.md) | {calls} | {good}/{len(run['events'])} | {len(run['records'])} | {valid}/{len(run['predictions'])} |")
    with (ROOT/"course/iterations/v8/control/summary.csv").open(encoding="utf8") as stream:
        stats={(r["group"],r["method"]):r for r in csv.DictReader(stream)}
    trials=[]
    for group,title in [("original","原正向"),("full","新增正向"),("reverse","新增反向")]:
        results=[stats[group,method] for method in ("midpoint","baran_discrete","joint")]
        counts={tuple(r[k] for k in ["pass","fail","review"]) for r in results}
        if len(counts)!=1:
            raise ValueError("Verdicts differ across baselines. Recheck interpretation.")
        trials.append("| "+title+" | "+" | ".join(r["reads"] for r in results)+" | "+" / ".join(counts.pop())+" |")
    return "\n".join([
        "### 查新结论与证据链（V8–V10）","",
        "**撤回核心算法首创主张。** [Baran 的 2004 年 MIT 硕士论文 §3.3](https://erikdemaine.org/theses/ibaran.pdf#page=35)"
        "已用可达椭圆筛选可能改变绕数的区间，仅对这些区间增加采样，最后用多边形计算绕数。"
        "其采样位置取决于两端距离。课程实现改用整数秒机载日志、位置误差界、多个参考点和有限补读预算。","",
        "[Wang 与 Bhattacharya 图 5](https://www.lehigh.edu/~sub216/local-files/workspace_planning_v2_9d525.pdf#page=3)已使用多障碍绕数向量。"
        "[CN108496132A 图 4 与步骤 S303–S304](https://patents.google.com/patent/CN108496132A/en)给出多目标环绕飞行控制。"
        "[CN114095130B 权项 1](https://patents.google.com/patent/CN114095130B/zh#claims)涉及缺包补传，"
        "[CN120913292A 权项 1](https://patents.google.com/patent/CN120913292A/zh#claims)涉及异常触发历史记录调取。"
        "在已核章节和权项中，尚未确认单一来源同时披露上述场景下的绕数触发补读。组合已有技术的风险高，现有证据不足以认定达到发明专利水平。","",
        "#### 大模型做了什么","",
        "本机 CPU 实际运行 Qwen2.5-1.5B-Instruct（Q4_K_M）。模型先规划查询，查看首轮命中和示例标题后再选词。"
        "V8 要求复制短语，10 条笔记均未通过格式或原句校验。V9 改为选择句子编号并初筛在线前十。两轮查询均访问 OpenAlex 与 Crossref。","",
        "| 版本 | 模型调用含重试 | 成功请求 | 按链接去重 | 笔记格式合格 |","|---|---:|---:|---:|---:|",*rows,"",
        f"V9 模型与人工主类一致 {n-len(checks['disagree'])}/{n}。两项专利被误列为其他，两篇相邻工作被误列为自适应绕数。"
        f"另有 {len(checks['unsupported'])} 条在线初筛标签缺乏可见文字支持。[分歧明细与完整队列]({V10}/crosscheck.md)。这些数据不能估算全库召回率。","",
        f"先独立核读 Baran，再由模型选中 [winding number Lipschitz]({V9}/round-1-query-1.json)，OpenAlex 确实返回了该文。"
        f"按原领域排序仅第 {old} 位。[第一次复核]({FIRST}/crosscheck.md)按关键词交叉匹配提到第 {rank} 位。"
        f"修正作者和年份后，作为已核题名置于第 {found} 位。V10 重放同一批结果，保留旧排名，未增加联网样本。","",
        "#### 更接近的算法对照","",
        "三种策略只改变取点位置。下表各列为累计读取点数，最后一列为每种策略得到的分类计数。","",
        "| 缺测样本 | 时间中点 | Baran 离散改写 | 多点联合启发式 | 通过 / 拒绝 / 复核 |",
        "|---|---:|---:|---:|---:|",*trials,"",
        "原先的 40.5% 节省仅相对固定补 4 点。中点策略没有超过距离平衡法，联合策略也没有减少读取总数。"
        "这些是合成轨迹，不包含实飞通信开销。详见[公式、条件和核读记录](course/iterations/v8/manual.md)与[逐例结果](course/iterations/v8/control/traces.csv)。","",
        "**待验证问题**　在多个目标共用同一批日志、链路往返昂贵时，能否仅凭当前观测同时选择一组时间戳，减少往返且不增加错误放行？"
        "先与批量二分、距离平衡和全量传输比较，分别记录往返、字节、错误放行与复核率。该问题仍需另行查新。"
    ])
