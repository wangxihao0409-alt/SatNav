# SatNav 无人机视觉语言导航与整圈任务核验

[2026 年无人机视觉语言导航综述（11 篇）](相关进展综述.md) · [Agent 使用指南](course/AGENT.md) · [V1 至 V11 过程档案](course/iterations/) · [语义排序](course/iterations/v6/20261228T164043Z-fa08f22a/review.md) · [离线复核页](course/iterations/v7/20261228T164305Z-3779eedc/review.html)

[汇报 PPT](course/SatNav.pptx) · [课堂讲稿](course/defense.md) · [首版检索记录](course/evidence/review.md) · [测试明细](course/results/orbit.json) · [原项目说明](README-upstream.md)

**研究问题**　无人机按指令绕楼一圈后应回到起点。只检查是否返回，能区分真正完成一圈和原路折返吗？

运行 SatNav 的原始成功判定后，21 条原路折返轨迹全部通过。课程扩展增加方向、绕行对象和采样完整性检查，拒绝了这 21 条轨迹。结论仅限本文构造的测试，原论文的成功率定义保持不变。

**本轮研究范围**　只纳入 2026 年首次提交的论文。完整综述、参考文献和各项结果的原始出处见[相关进展综述.md](相关进展综述.md)。

## 1　项目与论文

- Jiajun Jiang 等，[SatNav: A Scalable Benchmark for Long-Horizon UAV Vision-Language Navigation from Satellite Imagery](https://arxiv.org/html/2609.31507)，[NeurIPS 2026 官方列表](https://neurips.cc/Downloads/2026)，Evaluations & Datasets。
- [课程指定 CCF 目录](https://ccf.atom.im/)将 NeurIPS 列为人工智能 A 类。课程对该方向的认可、本届和历届选题记录仍需由任课方核查。
- [上游代码](https://github.com/Eku127/SatNav)采用 MIT 许可。首条可查[代码提交](https://github.com/Eku127/SatNav/commit/da64a4c12edbce8e292b5c29d83c9e4bd1a6b861)在 2026-09-10，距本次实验 2026-12-28 不足 12 个月。提交时间不能单独证明首次公开日期。课程分支从 `922690d` 建立。

### 论文总结

**【困难（问题）】** 城市级长距离导航要求无人机记住经过的地标和路口。重建三维城市成本高，已有基准难以同时覆盖大量城市与长距离任务。

**【创新点（解决方法）】** 道路走向和区域布局在俯视图中仍能辨认。作者按无人机位置与朝向旋转、裁剪卫星影像，模拟俯视观测，再用开放街图（OSM）标注自动生成路线与指令。SwiftVLN 允许更换记忆模块，便于比较长期记忆策略。

**【原文贡献（按[引言](https://arxiv.org/html/2609.31507#S1)三项顺序译述）】**

① 提出面向长距离、依赖记忆的无人机视觉语言导航基准 SatNav，利用卫星影像和 OSM 标注在 18 座城市自动生成约 11.8 万个任务。

② 设计边界、地标和路线三类互补任务，每类提供详细、自然、简洁三种指令，评估长期记忆和空间推理。

③ 评估经典导航模型及大型视觉语言模型，提出 SwiftVLN 并比较记忆增强方案，在真实飞行中验证卫星视角到无人机视角的迁移。

### 论文方法流程图

```mermaid
flowchart TD
 A[卫星影像与 OSM 标注] --> B[贡献① 自动生成城市轨迹和任务]
 B --> C[贡献② 边界、地标、路线任务]
 C --> D[三种语言风格的指令]
 A --> E[贡献① 根据位置与航向旋转裁剪]
 D --> F[贡献③ SwiftVLN 或对比模型]
 E --> F
 G[短期对话滑窗] --> F
 H[长期历史采样或压缩] --> F
 F --> I{预测动作}
 I -->|前进或转向| J[更新位置与航向]
 J --> E
 J --> G
 G -->|移出窗口的历史| H
 I -->|停止或达到上限| K[计算 SR、OS、SPL、NE 和步数]
 F -.-> L[贡献③ 实飞迁移实验]
 K -.-> M[课程新增 仅整圈指令核验绕向和缺测段]
 style M fill:#fff1cb,stroke:#b57300
```

原文表 2 中，未见城市上的 SwiftVLN 基准成功率为 53.7%，保留四轮重叠上下文后为 60.3%，提高 6.6 个百分点。原文表 3 的实飞实验每组 18 条，视觉适配器使总体成功率从 38.9% 提高到 55.6%。这两组数字均来自[原论文](https://arxiv.org/html/2609.31507#S5)，本次没有训练大模型或进行实飞。

## 2　公式与代码对照

行号以本课程分支添加注释后的文件为准。指标来自论文 §5.1.2，论文明确写出单次 SPL，其他行将文字定义整理为等价表达式。记 $d_t$ 为距目标距离，$r$ 为成功半径，$S_i$ 为单次成功值，$N$ 为任务数。表中聚合按任务取平均，比例以百分数报告。

| 指标或变量 | 数学定义或实现条件 | 文件和行号 |
|---|---|---|
| NE | $d_T$，最终测地距离，单位米 | [measures.py 139–145](satnav/task/measures.py#L139-L145) |
| 闭环分支 | 起终点距离小于 $r$ 时启用，曾离起点超过 $2r$ 才允许成功 | [measures.py 236–237](satnav/task/measures.py#L236-L237)、[291–298](satnav/task/measures.py#L291-L298) |
| SR | $100\sum_i S_i/N$。普通任务要求 STOP 且 $d_T<r$，闭环还要求已离开 | [measures.py 296–307](satnav/task/measures.py#L296-L307) |
| OS | 曾满足距离和离开条件即记 1，无需 STOP | [measures.py 644–679](satnav/task/measures.py#L644-L679) |
| 实际路程 | $P_i=\sum_t d(p_{t-1},p_t)$ | [measures.py 389–395](satnav/task/measures.py#L389-L395) |
| 参考路程 | $L_i=\sum_j d(q_{j-1},q_j)$，缺少有效路径时另有回退 | [measures.py 461–478](satnav/task/measures.py#L461-L478) |
| SPL | $S_i L_i/\max(L_i,P_i)$。参考长度非正时实现返回 0 | [measures.py 501–518](satnav/task/measures.py#L501-L518) |
| Steps | 每执行一次动作加 1，含转向和停止 | [env.py 212–213](satnav/core/env.py#L212-L213) |
| 短期记忆 $S_t$ | 窗口容量 $N_w$、重叠轮数 $N_o$，每次推进 $N_w-N_o$ 轮 | SwiftVLN [session.py 85–92](https://github.com/Eku127/SwiftVLN/blob/8dbf9248e8ec08c2d1ff89b0f5594f59842a221f/src/swiftvln/evaluation/inference/session.py#L85-L92)、[window.py 107–129](https://github.com/Eku127/SwiftVLN/blob/8dbf9248e8ec08c2d1ff89b0f5594f59842a221f/src/swiftvln/evaluation/inference/window.py#L107-L129) |
| 长期记忆 $L_t$ | 对窗口外历史采样或聚类压缩 | SwiftVLN [encoding.py 139–267](https://github.com/Eku127/SwiftVLN/blob/8dbf9248e8ec08c2d1ff89b0f5594f59842a221f/src/swiftvln/evaluation/inference/encoding.py#L139-L267)、[per_frame.py 27–67](https://github.com/Eku127/SwiftVLN/blob/8dbf9248e8ec08c2d1ff89b0f5594f59842a221f/src/swiftvln/modeling/history/per_frame.py#L27-L67) |

SatNav 代码中检索 `SatNav Sec. 5` 可定位新增注释。原文 Boundary 和 Route 半径 10 米，Landmark 为 30 米。上游代码按起终点距离判断是否使用闭环逻辑。SwiftVLN 属于独立仓库，上表链接固定到已核对的版本，未修改外部仓库。

## 3　近一年相关工作与 Agent 筛选过程

### 从返航成功到指令完成

[专题综述](相关进展综述.md)收录 2026 年 1 月 1 日至 12 月 31 日首次提交至 arXiv 的 11 篇论文。按 UTC 的 v1 日期筛选，多次修订只计一次。以下三个问题直接影响本项目的实验设计。

| 研究问题 | 近一年论文的证据 | 课程实验如何使用 |
|---|---|---|
| 能否利用沿途历史 | [SatNav 表 2](https://arxiv.org/html/2609.31507)中，SwiftVLN 在未见城市的成功率从 53.7% 提高到 60.3%，短时窗口之间重叠四轮 | 构造相同终点、不同飞行历史的轨迹 |
| 经过和停下有何差异 | [FaB-Fly 表 2](https://arxiv.org/html/2612.01211)中，FaB-Fly 和 LookasideVLN 按最终成功率和途中经过率排序相反 | 分别统计到过、停止和完成绕行 |
| 什么证据才算完成 | [AirInspect 表 2](https://arxiv.org/html/2612.22279)中，ActUAV 的导航成功率为 26.75%，取得有效巡检证据后的任务成功率为 20.88% | 另行检查方向和圈数，定位记录不足时保留待复核状态 |

这些论文分别研究历史记忆、停止与巡检取证。课程项目保留 SatNav 原评分，另对整圈指令核验沿途几何条件。仅限一年的检索不能证明方法首创，以下实验只讨论在给定条件下的表现。

### 搜索、核读与纠错

1. **规划。** 把无人机导航拆成任务数据、方向与空间记忆、进度与纠错、动作可行性四个问题。直接检索并核对了 9 篇文章。逐篇记录 arXiv 版本、题名和方法。
2. **检索。** [V11 初次运行](course/iterations/v11/20261231T124949Z-0ebf3be7/review.md)从 arXiv 按首次提交日期取得 8 条，合并后为 16 条。核读候选后新增 AirInspect 和 TriNav-UAV 两篇，最终选入 11 篇。候选集与参考文献分开保存。
3. **纠错。** 本地 Qwen2.5-1.5B 首轮把 16 条都分成运动与避障。[第二次运行](course/iterations/v11/20261231T125455Z-512dcf85/review.md)发现 9 条模型标签缺少对应关键词。随后改为单一主题按关键词标记，多主题交给模型选择，缺少线索时留待核读。分类仅帮助安排阅读，正式综述由原文核对和比较分析形成。
4. **复现。** [V11 过程档案](course/iterations/v11/)保留每次输入、实际返回、模型调用及源码。[筛选代码](course/annual.py)负责双重日期校验，[生成脚本](course/survey.py)检查引文和书目是否完全对应。历次旧检索只作开发记录，不计入本轮综述。

## 4　课程扩展的算法与实验

仅对明确要求指定方向整圈的任务调用 [certify](course/orbit.py)。传入米制平面坐标和秒级时间戳，不能直接传经纬度。整圈类型、方向和内部点由实验提供，尚未自动解析自然语言或提取建筑轮廓。原始成功值为 0 则直接拒绝。

**步骤一，定位缺测风险。** 设相邻观测为 $a,b$，时间差为 $\Delta t$，速度上界为 $v$，单次位置误差上界为 $e$。对每个固定参考点 $c$ 检查

$$
\|a-c\|+\|b-c\| > v\Delta t+2e.
$$

由三角不等式，任意符合假设的真实路径点到两观测的距离和不超过右端，因此真实路径在一个凸椭圆内。若参考点严格位于椭圆外，整段曲线可在避开参考点的情况下连续变为端点连线。若条件不成立，或观测位移超过右端，则标记该区间待复核。首尾之间另加虚拟闭合线，使用首尾距离加 $2e$ 作界。结论只针对按这条线闭合的路径。

**步骤二，检查方向。** 对每个内部点，设 $u=a-c,v'=b-c$，沿闭合折线求

$$
W(c)=\operatorname{round}\left(\frac{1}{2\pi}\sum \operatorname{atan2}(u_xv'_y-u_yv'_x, u\cdot v')\right).
$$

无待查段且全部绕数等于指定方向（逆时针 +1，顺时针 −1）才通过。复核状态下输出的绕数仅用于诊断。计算耗时随采样点数和参考点数的乘积增长。净绕数无法排除中途多绕再折返，有限个点也不能保证完整拍摄覆盖。

### 对照设计

[experiment.py](course/experiment.py) 直接调用上游 Success 类，用局部平面欧氏距离和位置接口替代仿真器，逐点回放后提交 STOP。五类各 21 条，均以起点为目标。标准半径 $R$ 从 35 到 55 米，间隔 1 米，每秒转 10°。折返组走四分之一圈再按原路线返回。反向组顺时针。局部组中心偏移 12 米，半径为 $18+(R-35)/5$ 米。缺测组删除第 4 至 16 秒的记录。两个参考点为 (−14,0) 和 (14,0)，速度上界 12 m/s，误差界 1 米。实验未额外注入定位噪声。

| 轨迹 | 原评分通过 | 中心单点加可达域通过 | 双点直接连线通过 | 完整规则通过 | 拒绝 | 复核 |
|---|---:|---:|---:|---:|---:|---:|
| 正向整圈 |21|21|21|21|0|0|
| 原路折返 |21|0|0|0|21|0|
| 反向绕行 |21|0|0|0|21|0|
| 局部绕行 |21|17|0|0|8|13|
| 中途缺测 |21|0|21|0|0|21|
| 合计 |105|38|42|21|50|34|

**如何解读。** 单点规则仍放行 17 条局部绕行。双点直接连线会对全部 21 条缺测样本给出通过。完整规则要求复核其中全部 21 条，另有 13 条局部绕行也转交复核。缺测组的原始路线确实是整圈，暂缓判定有成本。105 条是参数化反例，不能外推到真实飞行的误判率。

**为何不能直接补直线？** [test_indistinguishable](course/test_course.py) 在半径 40 米的圆上保留第 3 秒及以前、第 17 秒及以后的记录。在隐藏区间可以沿上方圆弧，也可经 (0,−32) 折线经过下方。两条轨迹符合速度上界，完整记录判定不同，删点后的记录却完全相同。程序报告区间编号 3，即第 3 至 17 秒，应优先查该段日志。

### 补查实验：能否少传一些机载记录？

补充检索使用 winding number、coverage、interval analysis 等词，发现已有研究将扩展绕数用于线扫传感器。因而将候选技术进一步限定为**根据多点绕数能否确定来选择补传时间戳**。这一组合仍需与自适应采样、选择性重传和区间分析文献继续比较。

假设遥测链路丢帧，机载端仍保存完整的 1 Hz 日志。[recover.py](course/recover.py) 只在可达域无法排除参考点时，从可疑区间中选时间跨度最长者，读取其中点记录并重新核验。一旦得到确定结论即停止。读不到、预算耗尽或没有可拆区间时保持复核，不虚构轨迹。

对上表 21 条缺测数据，全部补传需要 21 × 13 = 273 个点。按需补查分别有 5、4、11、1 条轨迹需要读取 1、2、3、4 个点，共 **50 个点，少读取 81.7%**，最终全部通过。[逐条记录](course/results/recovery.txt)列出每次查询的秒数。另在相同观测的反例中，补查后正确区分了上方圆弧和下方折线。此处只统计读取点数，未测量通信字节数、时延或能耗，也未证明该策略最优。

**补充固定间隔对照。** 同一批 21 条正向整圈的缺测记录，每条固定等距补 3 个点仍有 1 条无法确认。固定等距补 4 点共读取 84 点，按需方法读取 50 点，均确认全部 21 条。相对固定 4 点少读取 40.5%。[补充取点实验](course/iterations/v8/control/summary.csv)在同一批正向样本上用另外两种策略各读 49 点，因此这里的节省仅相对于固定方案。按需方法可能需要更多通信往返。[原始对照表](course/iterations/v4/control.csv)

## 5　安装、数据和运行

在项目根目录执行。实测 Windows、Python 3.13.15、CPU、Microsoft Edge。[锁定依赖](course/requirements.txt)用于示例、Agent、测试和截图。NumPy 处理坐标，Rasterio 和 pyproj 处理地图，OpenCV、SciPy、ImageIO 与 Pillow 负责图像，OmegaConf 与 PyYAML 加载配置，requests 查询 arXiv，Playwright 调用本机 Edge 截图。仅运行下面的示例无需训练依赖。

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r course/requirements.txt
.venv/Scripts/python -m pip check
.venv/Scripts/python -X utf8 examples/reference_follower_example.py
.venv/Scripts/python -X utf8 -m course.experiment
.venv/Scripts/python -X utf8 -m course.recover
.venv/Scripts/python -X utf8 -m course.compare_recovery
.venv/Scripts/python -X utf8 -m unittest -v course.test_course course.test_research course.test_evidence course.test_llm course.test_annual
.venv/Scripts/python -X utf8 course/agent.py
.venv/Scripts/python -X utf8 course/agent.py --online --goal "progress flight memory"
.venv/Scripts/python -X utf8 course/agent.py --llm --download-llm --search-live
```

- **示例数据**已在 [applications/resources](applications/resources/) 中，含合成 GeoTIFF、两个样例和 [YAML](applications/resources/satnav_example_task.yaml)。默认跑一条。前进 10 米、转向 15°、输入 224×224、上限 500 步。指定配置可追加 `--config applications/resources/satnav_example_task.yaml`。
- **整圈数据**由程序生成，无需下载，输出到 `output/orbit.json`。如需真实轨迹，先转为局部米制坐标并记录时间戳。完整基准的[任务标注](https://huggingface.co/datasets/Eku127/SatNav-Episodes-v0.1)与地图分开，依照[上游文档](README-upstream.md)和[数据许可](DATA_LICENSE.md)准备场景。模型训练与 SwiftVLN 依赖另见[作者仓库](https://github.com/Eku127/SwiftVLN)。
- **Agent** 默认按运行日筛选近十二个月内的核读资料。`--online` 添加在线候选，`--llm` 使用本地模型协助区分多个候选主题。结果写到独立目录。已提交的综述固定在课程截止快照，使用 `--survey` 重建，使用 `--sync-docs` 同步首页。见 [Agent 指南](course/AGENT.md)。
- **复现截图**在安装 Edge 的机器运行 `.venv/Scripts/python -X utf8 course/capture.py`。脚本重跑官方示例、实验与测试，把程序标准输出交给 Edge 渲染并截图，隐藏绝对路径。检索页从保存的 audit.json 生成。此命令会更新 course/results。针对 Windows 中文路径下 OpenCV 写图失败的问题，[examples.py](satnav/utils/examples.py#L196-L215)已改用编码后写入字节。

## 6　实测截图

**官方示例**　example_001 已知参考路径，68 步、实际路程 609.58 米、参考路程 616.19 米、终点误差 6.27 米。成功值与 SPL 均为 1，不能据此推断自主导航性能。

![官方轨迹](course/results/topdown_map_example.png)

![示例运行日志](course/results/reference.png)

**扩展与测试**　下图记录初版 9 项测试。V4 已通过 [18 项测试](course/iterations/v4/tests.txt)。V7 通过 [26 项测试](course/iterations/v7/tests.txt)。V10 通过 [37 项测试](course/iterations/v10/tests-final.txt)，包括模型证据拒绝、题名匹配和离散取点。复现命令为 `python -m unittest -v course.test_course course.test_research course.test_evidence course.test_llm`。初版测试覆盖原评分反例、五类轨迹、绕行方向、缺测、时间和速度异常、检索排序及模型格式修复。

![实验与测试输出](course/results/experiment.png)

[原始示例日志](course/results/reference.txt) · [实验日志](course/results/experiment.txt) · [检索输出](course/results/search.txt)

## 7　Git 与提交

近一年专题分支 `feat/recent-uav-review` 保存日期筛选、主题分类纠错和综述。大模型开发分支 `feat/llm-prior-art` 按实际执行顺序保留失败、重试和修订。[版本索引](course/iterations/)可定位各次源码和运行参数。课程分支 `course/satnav` 依次提交指标注释、Agent、检索快照、算法与测试、报告和演示文稿。使用下列命令核对。README.md 同步展示报告正文，使 GitHub 默认页可以直接阅读，原始说明保存在 README-upstream.md。

```bash
git status -sb
git log --oneline 922690d..HEAD
git diff --stat 922690d..HEAD
git diff 922690d..HEAD -- satnav/task/measures.py
```

### GitHub 交付

[个人 Fork](https://github.com/wangxihao0409-alt/SatNav) 的默认分支为 master。原作者仓库为 upstream，个人仓库为 origin。保留 course/satnav 、feat/research-agent 和 feat/evidence-agent 的提交记录。使用 [Git 提交历史](https://github.com/wangxihao0409-alt/SatNav/commits/master/) 和 [过程档案](course/iterations/) 核对演进。

后续每次运行都会创建新的目录。提交前检查内容，仅添加需要公开的目录。检索词和使用的研究构思会出现在报告内，注意保留未公开方案。
