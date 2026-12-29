"""Build the course survey and refresh the shared audit section from archived runs."""
import csv
import json
from pathlib import Path
if __package__:
    from .findings import evidence
else:
    from findings import evidence

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "course/iterations"


def generate():
    dataset = ARCHIVE / "v7/20261228T164305Z-3779eedc/input.json"
    records = json.loads(dataset.read_text(encoding="utf8"))
    papers = [r for r in records if r["kind"] == "论文"]
    patents = [r for r in records if r["kind"] == "专利"]
    parsed = sum(r["topic"] == "已解析" for r in patents)
    reviewed = sorted((r for r in papers if r["checked"]), key=lambda r: r["rank"])
    with (ARCHIVE / "v4/control.csv").open(encoding="utf-8-sig") as f:
        results = {r["schedule"]: r for r in csv.DictReader(f)}

    lines = [
        "# 无人机视觉语言导航与整圈巡检核验的相关进展综述",
        "",
        "[课程报告](report.md) · [Agent 迭代记录](course/iterations/) · "
        "[论文排序](course/iterations/v6/20261228T164043Z-fa08f22a/review.md) · "
        "[专利核查](course/iterations/v5/20261228T163949Z-ef320471/review.md)",
        "",
        "无人机接到“逆时针绕楼一圈后返回起点”的指令，飞过第一个拐角便原路折返，也能回到目标附近。"
        "要判断任务是否完成，需要同时回答两个问题。航迹是否按指定方向环绕了目标？如果中途丢失了定位记录，剩余证据还能否支持这一结论？",
        "",
        "## 本轮查新",
        "",
        evidence(),
        "",
        "## 1　从导航成功率到绕行核验",
        "",
        "[SatNav](https://arxiv.org/html/2609.31507#S1) 将卫星影像与开放街图标注结合，"
        "在 18 座城市构建约 11.8 万条导航任务。边界任务要求模型跟踪绕行进度，地标和路线任务则考察方位判断与连续决策。"
        "论文表 2 中，SwiftVLN 在未见城市的成功率从基准的 53.7% 提升至保留四轮上下文时的 60.3%。"
        "这一对照说明记忆设计会影响导航成功率。",
        "",
        "整圈任务还涉及评分能否区分不同路线。[原评分代码](satnav/task/measures.py#L291-L307)"
        "检查是否曾离开起点、是否靠近目标并停止。在起终点重合的测试中，原路折返也可能满足这些条件。"
        "本课程因此保留原分数，并为明确要求整圈的任务单独核对方向和圈数。",
        "",
        "## 2　轨迹不确定性、缺测恢复与回路证明",
        "",
        "相关研究从三个角度处理记录不完整的问题。采样研究决定何时记录位置，缺测恢复研究估计没有记录的位置，"
        "回路验证研究则判断已有观测能否支持某个几何结论。下表按融合排序列出已核读摘要的代表工作。",
        "",
        "| 代表论文 | 原始名次 → 融合名次 | 已有方法与需要比较之处 |",
        "|---|---:|---|",
    ]
    for r in reviewed:
        note = r["checked"].removeprefix("摘要已核读。")
        lines.append(f"| [{r['title']}]({r['url']}) | {r['original']} → {r['rank']} | {note} |")
    lines += [
        "",
        "[时空棱柱地图匹配研究](https://www.mdpi.com/2220-9964/5/11/204)利用时间和速度约束缩小可能路径范围。"
        "[线扫传感器覆盖研究](https://www.sciencedirect.com/science/article/pii/S0888613X24000495)已用扩展绕数估计区域覆盖次数。"
        "这些成果表明，单独使用可达区域、绕数或自适应采样，都不足以说明本项目具有独创性。",
        "",
        "## 3　无人机巡检复查与数据重传专利",
        "",
        "已有技术可以在通信丢包后请求重传，也可以在无法判断巡检结果时安排无人机复飞。"
        "本项目研究的场景是机载端仍有完整日志，地面端只需确定绕行是否成立。"
        "这里需要比较触发补查的依据、请求的数据以及终止条件。",
        "",
        "| 公开号 | 自动读取 | 已核对的范围及内容 |",
        "|---|---|---|",
    ]
    for r in sorted(patents, key=lambda r: r["key"]):
        status = "取得权项" if r["topic"] == "已解析" else "HTTP 503"
        note = r["checked"] or "本轮未逐项核读，不能据此排除相关性。"
        lines.append(f"| [{r['key']}]({r['url']}) | {status} | {note} |")
    lines += [
        "",
        "## 4　课程创新假设与对照结果",
        "",
        "候选方法先用速度上界、采样间隔和定位误差界，判断目标内部的参考点是否可能落入缺测段的可达范围。"
        "若存在不确定区间，程序选取其中持续时间最长的一段，读取其中点的机载记录并重新核验。"
        "当全部参考点的绕数都能确定时停止读取。证据不足则保留复核状态。",
        "",
        "[对照实验](course/iterations/v4/control.csv)使用 21 条合成正向整圈轨迹，每条删除 13 个位置记录，机载日志保持完整。",
        "",
        "| 读取策略 | 读取点数 | 通过 | 仍需复核 |",
        "|---|---:|---:|---:|",
    ]
    for key, name in [("fixed-13","全部补读"), ("fixed-3","每条固定补 3 点"),
                      ("fixed-4","每条固定补 4 点"), ("adaptive","按需补读")]:
        r = results[key]
        lines.append(f"| {name} | {r['reads']} | {r['pass']} | {r['review']} |")
    saving = 1 - int(results["adaptive"]["reads"]) / int(results["fixed-4"]["reads"])
    lines += [
        "",
        f"在这批正例上，按需补读与固定补 4 点都确认了全部轨迹，按需策略少读了 {saving:.1%} 的位置记录。"
        "按需策略可能增加通信往返。实验尚未测量实际字节数和延迟，也无法用这批正例估算错误放行率。",
        "",
        "## 5　早期检索范围（V4–V7）",
        "",
        f"本综述由 [SatNav Agent](course/agent.py) 根据[归档输入]({dataset.relative_to(ROOT).as_posix()})、"
        f"[核读笔记](course/checked.json)和实验结果生成。候选集包含 {len(papers)} 条论文记录和 {len(patents)} 件专利。"
        f"其中 {len(reviewed)} 篇论文有摘要核读笔记，{parsed} 件专利自动取得权项，其余自动请求失败，表中另列网页核读内容。"
        "论文候选来自 OpenAlex 与 Crossref，专利来自 Google Patents 及已知种子。未对所有候选进行全文或同族核查。",
        "",
        "**结论**　V8–V10 新增了直接的算法先例和反向缺测对照。不同版本的候选集可能重合，数量不相加。"
        "有限检索不能证明全球无人做过，也不能保证取得发明专利。",
        "",
        "在项目根目录运行 `python course/agent.py --survey` 可从相同快照重新生成本文件。",
    ]
    return "\n".join(lines)+"\n"


def write():
    dest = ROOT / "相关进展综述.md"
    dest.write_text(generate(), encoding="utf8")
    print(dest.name)


def sync():
    report = ROOT / "report.md"
    text = report.read_text(encoding="utf8")
    begin,end="<!-- prior-art:start -->","<!-- prior-art:end -->"
    if text.count(begin)!=1 or text.count(end)!=1 or text.index(begin)>text.index(end):
        raise ValueError("Check prior-art section markers")
    body=text.split(begin)[0]+begin+"\n"+evidence()+"\n"+end+text.split(end)[1]
    write()
    for path in (report,ROOT/"README.md"):
        path.write_text(body,encoding="utf8")
        print(path.name)
