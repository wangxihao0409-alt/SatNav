# SatNav 无人机视觉语言导航与整圈任务核验

[Agent 生成的相关进展综述](相关进展综述.md) · [Agent 使用指南](course/AGENT.md) · [V1 至 V10 过程档案](course/iterations/) · [语义排序](course/iterations/v6/20261228T164043Z-fa08f22a/review.md) · [离线复核页](course/iterations/v7/20261228T164305Z-3779eedc/review.html)

[汇报 PPT](course/SatNav.pptx) · [课堂讲稿](course/defense.md) · [首版检索记录](course/evidence/review.md) · [测试明细](course/results/orbit.json) · [原项目说明](README-upstream.md)

**研究问题**　无人机按指令绕楼一圈后应回到起点。只检查是否返回，能区分真正完成一圈和原路折返吗？

运行 SatNav 的原始成功判定后，21 条原路折返轨迹全部通过。课程扩展增加方向、绕行对象和采样完整性检查，拒绝了这 21 条轨迹。结论仅限本文构造的测试，原论文的成功率定义保持不变。

**查新更新**　已找到核心算法的 2004 年先例。见[大模型检索](course/iterations/v9/20261229T060552Z-c03d101b/review.md)、[优先复核表](course/iterations/v10/20261229T060956Z-33dd618d/crosscheck.md)和第 3 节的重新对照。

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

## 3　如何用 Agent 寻找创新点

参照[李宏毅 2026 春季机器学习 HW2，AI Agent as an AI Engineer](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php)的规划、执行、反馈、修正思路，把任务改为查找能推翻方案的先前工作。实现见 [agent.py](course/agent.py) 和 [研究助手指令](course/AGENT.md)。

Windows x64 在安装 requests 后双击 [Search-SatNav.cmd](Search-SatNav.cmd) 选 7，或运行 `python course/agent.py --llm --download-llm --search-live`。首次下载约 1.2 GB。已有缓存时选 8 可仅用本地模型。后续执行 `python course/agent.py --sync-docs` 从已审阅快照同步报告、首页和综述。

<!-- prior-art:start -->
### 查新结论与证据链（V8–V10）

**撤回核心算法首创主张。** [Baran 的 2004 年 MIT 硕士论文 §3.3](https://erikdemaine.org/theses/ibaran.pdf#page=35)已用可达椭圆筛选可能改变绕数的区间，仅对这些区间增加采样，最后用多边形计算绕数。其采样位置取决于两端距离。课程实现改用整数秒机载日志、位置误差界、多个参考点和有限补读预算。

[Wang 与 Bhattacharya 图 5](https://www.lehigh.edu/~sub216/local-files/workspace_planning_v2_9d525.pdf#page=3)已使用多障碍绕数向量。[CN108496132A 图 4 与步骤 S303–S304](https://patents.google.com/patent/CN108496132A/en)给出多目标环绕飞行控制。[CN114095130B 权项 1](https://patents.google.com/patent/CN114095130B/zh#claims)涉及缺包补传，[CN120913292A 权项 1](https://patents.google.com/patent/CN120913292A/zh#claims)涉及异常触发历史记录调取。在已核章节和权项中，尚未确认单一来源同时披露上述场景下的绕数触发补读。组合已有技术的风险高，现有证据不足以认定达到发明专利水平。

#### 大模型做了什么

本机 CPU 实际运行 Qwen2.5-1.5B-Instruct（Q4_K_M）。模型先规划查询，查看首轮命中和示例标题后再选词。V8 要求复制短语，10 条笔记均未通过格式或原句校验。V9 改为选择句子编号并初筛在线前十。两轮查询均访问 OpenAlex 与 Crossref。

| 版本 | 模型调用含重试 | 成功请求 | 按链接去重 | 笔记格式合格 |
|---|---:|---:|---:|---:|
| [V8 自由生成](course/iterations/v8/20261229T060314Z-dc67134a/review.md) | 23 | 7/12 | 38 | 0/10 |
| [V9 限定选词](course/iterations/v9/20261229T060552Z-c03d101b/review.md) | 22 | 12/12 | 68 | 10/10 |

V9 模型与人工主类一致 6/10。两项专利被误列为其他，两篇相邻工作被误列为自适应绕数。另有 3 条在线初筛标签缺乏可见文字支持。[分歧明细与完整队列](course/iterations/v10/20261229T060956Z-33dd618d/crosscheck.md)。这些数据不能估算全库召回率。

先独立核读 Baran，再由模型选中 [winding number Lipschitz](course/iterations/v9/20261229T060552Z-c03d101b/round-1-query-1.json)，OpenAlex 确实返回了该文。按原领域排序仅第 51 位。[第一次复核](course/iterations/v10/20261229T060905Z-0c468410/crosscheck.md)按关键词交叉匹配提到第 8 位。修正作者和年份后，作为已核题名置于第 1 位。V10 重放同一批结果，保留旧排名，未增加联网样本。

#### 更接近的算法对照

三种策略只改变取点位置。下表各列为累计读取点数，最后一列为每种策略得到的分类计数。

| 缺测样本 | 时间中点 | Baran 离散改写 | 多点联合启发式 | 通过 / 拒绝 / 复核 |
|---|---:|---:|---:|---:|
| 原正向 | 50 | 49 | 49 | 21 / 0 / 0 |
| 新增正向 | 130 | 129 | 129 | 63 / 0 / 0 |
| 新增反向 | 130 | 129 | 129 | 0 / 63 / 0 |

原先的 40.5% 节省仅相对固定补 4 点。中点策略没有超过距离平衡法，联合策略也没有减少读取总数。这些是合成轨迹，不包含实飞通信开销。详见[公式、条件和核读记录](course/iterations/v8/manual.md)与[逐例结果](course/iterations/v8/control/traces.csv)。

**待验证问题**　在多个目标共用同一批日志、链路往返昂贵时，能否仅凭当前观测同时选择一组时间戳，减少往返且不增加错误放行？先与批量二分、距离平衡和全量传输比较，分别记录往返、字节、错误放行与复核率。该问题仍需另行查新。
<!-- prior-art:end -->

### V7 复核入口与当时的判断

本地双击 Search-SatNav.cmd 选 6，即可筛选 81 篇论文和 9 件候选专利，核对原文并导出个人笔记。选 4 进行专利检索，选 5 复现语义排序。[安装与参数说明](course/AGENT.md)含完整命令。

![本地复核页截图](course/iterations/v7/20261228T164305Z-3779eedc/desk.png)

**V7 反证。** [Proving the existence of loops in robot trajectories](https://arxiv.org/abs/1712.01341) 已利用拓扑度和有界误差验证机器人轨迹中存在回路。只声称“能在不确定条件下验证回路”缺乏依据。课程候选点进一步限定为对给定内部点集合及指定绕向，判断哪些日志缺口足以影响结论，并据此选择补读中点及提前停止。仍需逐项核查相近方法和可组合性。

#### V5 专利检索

[首次检索](course/iterations/v5/20261228T163825Z-7e265829/review.md)使用 4 组中英文查询，发现 4 件，合并 5 件已知种子共 9 件。程序只在同一权项内匹配绕向、不确定性、缺测、补查和中点，保留权项编号。[失败重试](course/iterations/v5/20261228T163949Z-ef320471/review.md)复用已成功记录，仍只有 2 件共 15 个权项解析成功。另 7 件出现 HTTP 503，其中 6 件通过网页另行查看了权项 1 的内容或片段。[核读记录](course/checked.json)与自动结果分开保存。US20200236174A1 本轮未重新核实，早期笔记仅涉及首项开头。未展开全部从属关系及全球专利同族。

#### V6 排序对照

在 V4 的 81 篇在线题名中，按主题先标出 15 篇优先阅读资料，见[冻结标签](https://github.com/wangxihao0409-alt/SatNav/blob/77ae8dd/course/benchmark.json)。MiniLM 在本地 CPU 上分别编码标题与四个英文研究问题，对有效词元做均值池化并归一化，以最大余弦相似度排序。设原名次和语义名次为 $r_1,r_2$，倒数排名融合得分为 $1/(8+r_1)+1/(8+r_2)$。指标只针对这批开发集。标签由本次项目按题名制定，未经过独立专家盲评。

|排序|前十优先阅读数|前十精确率|前十召回率|
|---|---:|---:|---:|
|V4 原排序|7|70%|46.7%|
|仅 MiniLM|6|60%|40.0%|
|倒数排名融合|9|90%|60.0%|

[逐条结果](course/iterations/v6/20261228T164043Z-fa08f22a/review.md)显示，回路论文去掉人工种子后排在原列表第 35 位，语义排序第 3 位，融合第 7 位，在回路问题下第 1 位。融合前十仍漏掉 6 篇优先资料，故保留各子问题的分组列表。MiniLM 用于题名向量计算，V6 未调用生成式大模型规划检索词。

### V4 论文检索基线

Windows 用户配置好 Python 和 requests 后，在本地项目根目录双击 [Search-SatNav.cmd](Search-SatNav.cmd)。选择 1 联网，选择 2 在已有 75 条在线记录上离线复核，选择 3 阅读背景文献与专利笔记。支持命令行自定义问题。详细操作见 [Agent 使用指南](course/AGENT.md)。

1. **规划。** 把候选方案拆为有向绕行、缺测不确定性与按需补查。第一轮查研究问题和相关术语。可选大模型只生成查询，不执行模型返回的程序。模型格式不符时提示修正，失败回退到规则计划。
2. **检索。** 每个问题分别查询 OpenAlex 和 Crossref，默认各取前 8 条。按规范化链接去重，合并相同 DOI 的来源。记录题名、年份、标题或摘要的命中原词、请求失败和重试。人工专利笔记分开统计。
3. **反馈。** 根据第一轮领域内在线结果的最少命中特征补查。同样的题名在多个来源出现只按链接计一次。V4 的[第一轮](course/iterations/v4/20261228T092950Z-3675f3af/round-1.json)中补查命中为 0，[第二轮](course/iterations/v4/20261228T092950Z-3675f3af/plan-2.json)转查误差椭圆、自适应采样、飞行数据和遥测重传。
4. **反证。** [V4 联网记录](course/iterations/v4/20261228T092950Z-3675f3af/review.md)有 81 条去重在线文献、4 条背景资料、5 条人工核读专利笔记。12 组请求中 11 组成功，1 组超时后遇到 429 限流。Google Patents 自动请求遇到 503，新增专利通过中英文检索链接人工核查。V4 运行使用规则规划，模型接口仅通过模拟响应验证。
5. **纠错。** 在[第三版的固定结果集](course/iterations/v3/20261228T092646Z-23597451/review.md)上重放，修正 6 条标签或领域归属。刀具切削误命中被降权。缺测从 1 条变为 3 条，补查从 0 条变为 3 条。领域内绕向从 1 条变为 0 条，显示检索仍有盲点。详情见[逐条差异](course/iterations/v4/20261228T092939Z-d73a5d02/diff.json)。

**查新后如何修改主张。** [误差椭圆自适应采样](https://doi.org/10.1553/giscience2013s169)已公开利用不确定性控制采样率。[CN114095130B 权项 1](https://patents.google.com/patent/CN114095130B/zh#claims)涉及丢包重传，[CN112180955B 权项 1](https://patents.google.com/patent/CN112180955B/zh#claims)涉及视觉反馈触发复查。因此放弃“误差椭圆加自适应采样”的宽泛主张，聚焦哪些缺测段会改变指定绕行结论、如何选择补读时间戳、何时停止。详见[人工复核和对照理由](course/iterations/v4/notes.md)。

### V1 原始记录（为复现保留）

1. **制定检索计划。** 从原评分反例拆出整圈方向、缺测可达域和任务完成三组特征。先找相同问题，再查构成技术。可选模型生成三条查询，格式错误时反馈重试，仍失败则使用规则计划。网页文字只作为输入数据。
2. **调用工具。** Crossref 每次取前 10 项，按 URL 去重。另加入 8 条人工整理的论文、数学资料和专利种子。专利通过查询链接人工复查，脚本没有自动解析专利权利要求。
3. **观察后改写查询。** 统计标题、摘要或种子标签中的特征命中数。证据较少的“缺测可达域”触发第二轮时空棱柱查询。每类命中计 3 分，每个不同目标词计 1 分。排序仅用于决定阅读顺序。
4. **人工排除误命中。** 例如检索结果中的球头刀具轨迹也有 winding number，不能直接当作无人机现有方案。第二轮找到的时空棱柱工作说明速度上界约束已有先例，因此将候选点缩小到缺测时的多点整圈核验。

V1 采用规则规划模式，未连接真实大模型。模型失败重试由模拟响应测试。主记录 6 次请求，5 次成功，1 次超时，合计 39 条去重在线结果与 8 条种子。[单独重试](course/evidence/retry.txt)另得到 10 个标题，未并入 47 条。后续再次请求摘要时仍遇到超时。可查[查询清单](course/evidence/review.md)和[原始记录](course/evidence/audit.json)。

![检索记录截图](course/results/search.png)

### 最接近工作的差异与反证

| 已有工作 | 已有技术 | 对本方案的影响 |
|---|---|---|
| [SatNav §5.1.2](https://arxiv.org/html/2609.31507#S5.SS1.SSS2) | 离开、返回和停止 | 保留原判定，增加独立整圈检查 |
| [绕数与同伦讲义](https://jeffe.cs.illinois.edu/teaching/comptop/2020/notes/02-winding-number.html) | 闭曲线对点的绕数 | 不能把累计有向角本身作为创新 |
| [平面线扫传感器的覆盖次数与探索面积估计](https://www.sciencedirect.com/science/article/pii/S0888613X24000495) | 通过扩展绕数评估传感器扫过的区域 | 用绕数评估覆盖也有先例，应重点查缺测段触发的按需补查 |
| [时空棱柱地图匹配](https://www.mdpi.com/2220-9964/5/11/204) | 用时间与速度约束可能路径 | 可达区域本身已有先例，需检验其与绕数判定的结合 |
| [CN111928825B](https://patents.google.com/patent/CN111928825B/zh) | 连续环绕的倾斜摄影航线 | 规划环绕路线已有公开方案 |
| [WO2020014909A1](https://patents.google.com/patent/WO2020014909A1/zh) | 多视角模型辅助环绕拍摄和轨迹调整 | 仅增加参考视角不足以支持独创性 |
| [US11532125B2](https://patents.google.com/patent/US11532125B2/en) | 基于三维模型的覆盖航线规划 | 区分目标表面成像覆盖与轨迹绕行判定 |

补充检索词包括“无人机 环绕 拍摄 角度 一圈 完成 航点”、UAV inspection coverage gap、winding number trajectory uncertainty。上述材料限公开页面和部分正文，未完成全球同族、非英语资料及逐项权利要求检索。

**早期候选构思（核心算法已有先例）**　在已有返航判定之后，以目标内部参考点集合、带时间戳的位置、速度上界和定位误差为输入，先逐段排除可能改变绕数的缺测区间。只在全部区间可核验时比较各参考点的有向绕数与指令，否则返回需要补查的区间编号。可验证的效果是阻止折返和部分目标绕行直接获得整圈通过，并把复核定位到具体区间。

**新颖性边界**　新增查新已找到选择性采样求绕数的直接先例。早期方案仅作课程实现，保留多目标日志调度作为研究问题。根据[专利法第 22 条](https://www.cnipa.gov.cn/art/2020/11/23/art_97_155167.html)，新颖性、创造性、实用性需要分别判断。有限检索不能证明全球无人做过，也不能保证可授权。若考虑申请，先与学校确认公开和申请顺序。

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

**补充固定间隔对照。** 同一批 21 条正向整圈的缺测记录，每条固定等距补 3 个点仍有 1 条无法确认。固定等距补 4 点共读取 84 点，按需方法读取 50 点，均确认全部 21 条。相对固定 4 点少读取 40.5%。按需方法可能需要更多通信往返。[原始对照表](course/iterations/v4/control.csv)

## 5　安装、数据和运行

在项目根目录执行。实测 Windows、Python 3.13.15、CPU、Microsoft Edge。[锁定依赖](course/requirements.txt)用于示例、Agent、测试和截图。NumPy 处理坐标，Rasterio 和 pyproj 处理地图，OpenCV、SciPy、ImageIO 与 Pillow 负责图像，OmegaConf 与 PyYAML 加载配置，requests 查询 Crossref，Playwright 调用本机 Edge 截图。仅运行下面的示例无需训练依赖。

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r course/requirements.txt
.venv/Scripts/python -m pip check
.venv/Scripts/python -X utf8 examples/reference_follower_example.py
.venv/Scripts/python -X utf8 -m course.experiment
.venv/Scripts/python -X utf8 -m course.recover
.venv/Scripts/python -X utf8 -m course.compare_recovery
.venv/Scripts/python -X utf8 -m unittest -v course.test_course course.test_research course.test_evidence
.venv/Scripts/python -X utf8 course/agent.py
.venv/Scripts/python -X utf8 course/agent.py --online --goal "UAV boundary inspection winding number trajectory uncertainty"
```

- **示例数据**已在 [applications/resources](applications/resources/) 中，含合成 GeoTIFF、两个样例和 [YAML](applications/resources/satnav_example_task.yaml)。默认跑一条。前进 10 米、转向 15°、输入 224×224、上限 500 步。指定配置可追加 `--config applications/resources/satnav_example_task.yaml`。
- **整圈数据**由程序生成，无需下载，输出到 `output/orbit.json`。如需真实轨迹，先转为局部米制坐标并记录时间戳。完整基准的[任务标注](https://huggingface.co/datasets/Eku127/SatNav-Episodes-v0.1)与地图分开，依照[上游文档](README-upstream.md)和[数据许可](DATA_LICENSE.md)准备场景。模型训练与 SwiftVLN 依赖另见[作者仓库](https://github.com/Eku127/SwiftVLN)。
- **Agent** 默认离线读取 4 条背景资料和 5 条专利笔记。每次在 `course/iterations/runs` 新建独立子目录，指定 `--out` 也不会复用旧目录。可选环境变量 `PLANNER_URL` 指向可信的 chat completions 完整端点，`PLANNER_MODEL` 设为模型名，`PLANNER_KEY` 只通过环境传入。启用后将发送研究主题和部分标题。未设置时使用规则规划，特征字典专为整圈核验设计。换领域需同步调整 research.py 中的 FEATURES、DOMAIN、第二轮补搜词和种子。
- **复现截图**在安装 Edge 的机器运行 `.venv/Scripts/python -X utf8 course/capture.py`。脚本重跑官方示例、实验与测试，把程序标准输出交给 Edge 渲染并截图，隐藏绝对路径。检索页从保存的 audit.json 生成。此命令会更新 course/results。针对 Windows 中文路径下 OpenCV 写图失败的问题，[examples.py](satnav/utils/examples.py#L196-L215)已改用编码后写入字节。

## 6　实测截图

**官方示例**　example_001 已知参考路径，68 步、实际路程 609.58 米、参考路程 616.19 米、终点误差 6.27 米。成功值与 SPL 均为 1，不能据此推断自主导航性能。

![官方轨迹](course/results/topdown_map_example.png)

![示例运行日志](course/results/reference.png)

**扩展与测试**　下图记录初版 9 项测试。V4 已通过 [18 项测试](course/iterations/v4/tests.txt)。V7 通过 [26 项测试](course/iterations/v7/tests.txt)。V10 通过 [37 项测试](course/iterations/v10/tests-final.txt)，包括模型证据拒绝、题名匹配和离散取点。复现命令为 `python -m unittest -v course.test_course course.test_research course.test_evidence course.test_llm`。初版测试覆盖原评分反例、五类轨迹、绕行方向、缺测、时间和速度异常、检索排序及模型格式修复。

![实验与测试输出](course/results/experiment.png)

[原始示例日志](course/results/reference.txt) · [实验日志](course/results/experiment.txt) · [检索输出](course/results/search.txt)

## 7　Git 与提交

大模型开发分支 `feat/llm-prior-art` 按实际执行顺序保留失败、重试和修订。[版本索引](course/iterations/)可定位各次源码和运行参数。课程分支 `course/satnav` 依次提交指标注释、Agent、检索快照、算法与测试、报告和演示文稿。使用下列命令核对。README.md 同步展示报告正文，使 GitHub 默认页可以直接阅读，原始说明保存在 README-upstream.md。

```bash
git status -sb
git log --oneline 922690d..HEAD
git diff --stat 922690d..HEAD
git diff 922690d..HEAD -- satnav/task/measures.py
```

### GitHub 交付

[个人 Fork](https://github.com/wangxihao0409-alt/SatNav) 的默认分支为 master。原作者仓库为 upstream，个人仓库为 origin。保留 course/satnav 、feat/research-agent 和 feat/evidence-agent 的提交记录。使用 [Git 提交历史](https://github.com/wangxihao0409-alt/SatNav/commits/master/) 和 [过程档案](course/iterations/) 核对演进。

后续每次运行都会创建新的目录。提交前检查内容，仅添加需要公开的目录。检索词和使用的研究构思会出现在报告内，注意保留未公开方案。
