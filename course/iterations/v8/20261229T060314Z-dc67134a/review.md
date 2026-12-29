# 本地大模型反证检索

Qwen2.5-1.5B-Instruct-Q4_K_M，固定随机种子 42。每次返回的提示、输出和用量均保存在同一目录。

## 生成的检索词

主题 | 首轮 | 反馈后
---|---|---
geometry|verify UAV loop|verify UAV loop geometry
telemetry|retrieve position error|retrieve position error telemetry
combined|cross-domain method|cross-domain method geometry telemetry

在线请求成功 7/12 组，去重在线记录 38 条。

## 已核资料的模型分类

以下资料来自另行核读的来源。模型只看英文摘要笔记，所列短语逐字核对笔记，不是原文引语。分类失败时保留待核查，模型结论不替代人工判读。

证据 | 首要类别 | 命中笔记短语 | 原文核读
---|---|---|---
[B04](https://erikdemaine.org/theses/ibaran.pdf#page=35) §3.3，命题 13、图 3-3、定理 6|unverified||有界速度曲线、椭圆判别、选择性补采和绕数停止条件均已有先例。原文按端点距离取样，不是固定时间中点。
[W18](https://www.lehigh.edu/~sub216/local-files/workspace_planning_v2_9d525.pdf#page=3) 图 5，路径标记|unverified||多目标绕数向量已用于路径区分，不能只靠增加参考点主张首创。
[R18](https://arxiv.org/abs/1712.01341) 摘要|unverified||已能验证误差范围内存在回路。需区分是否按要求环绕特定对象。
[E13](https://doi.org/10.1553/giscience2013s169) 摘要|unverified||用误差椭圆控制采样已有先例。
[H12](https://pure.au.dk/portal/en/publications/homotopic-polygonal-line-simplification/) 摘要|unverified||已知路径的保形简化与主动读取缺失观测的问题不同。
[CN114095130B](https://patents.google.com/patent/CN114095130B/zh#claims) 权利要求 1|unverified||无人机丢包按需重传和缓存不可用时停止已公开。
[CN112180955B](https://patents.google.com/patent/CN112180955B/zh#claims) 权利要求 1|unverified||证据不足触发重新检查已有先例，复飞拍照与读取机载记录仍有区别。
[CN113112640A](https://patents.google.com/patent/CN113112640A/zh#claims) 权利要求 1|unverified||机载飞行日志流式上传属于已有方案。
[CN120913292A](https://patents.google.com/patent/CN120913292A/zh#claims) 权利要求 1|unverified||异常触发调阅历史记录已有先例。这里的判定目标是操作归因。
[CN111781954A](https://patents.google.com/patent/CN111781954A/zh#claims) 权利要求 1|unverified||按航点数量分割任务涉及执行前调度，不能直接当作缺测核验。

## 在线候选（未逐篇核验）

- [Geometry-Guided RGB–Depth Handover for Terrain-Aware UAV Landing: A Software-in-the-Loop Study](https://doi.org/10.47852/bonviewlvdc620212119)
- [Optimized Falcon Verify on Cortex-M4 for Post-Quantum secure UAV communications](https://doi.org/10.1016/j.icte.2024.11.002)
- [UAV-GeoLoc: A Large-vocabulary Dataset and Geometry-Transformed Method for UAV Geo-Localization supp1-3588061.avi](https://doi.org/10.1109/lra.2025.3588061/mm1)
- [Design–Verify–Validate Framework for Additively Manufactured Polymer Lifting Attachments in UAV Cargo Systems](https://doi.org/10.3390/drones10070514)
- [Error Separation Techniques Based on Telemetry and Tracking Data for Ballistic Missile](https://doi.org/10.5772/24761)
- [It is better to Verify: Semi-Supervised Learning with a human in the loop for large-scale NLU models](https://doi.org/10.18653/v1/2021.dash-1.2)
- [UAV-Mounted Multichannel Subsurface Imaging System: Impact of Flight Path Deviations and Positioning Errors](https://doi.org/10.23919/eucap68105.2026.11612640)
- [Multi-model hypothesize-and-verify approach for incremental loop closure verification](https://doi.org/10.1109/sii.2016.7844091)
- [Telemetry Error Measurements Using Pseudo-Random Signals](https://doi.org/10.1109/tset.1964.4335603)
- [Standardized Cross-Domain Telemetry Pipelines for Real-Time AI-Driven Network Control Planes](https://doi.org/10.2139/ssrn.5989194)
- [Cross-Domain Structural Validation of HIMI: Deterministic State Classification Across Marine Telemetry, Energy Infrastructure, and Global Climate Time-Series](https://doi.org/10.2139/ssrn.6937258)
- [Cross-Domain Structural Validation of HIMI: Deterministic State Classification Across Marine Telemetry, Energy Infrastructure, and Global Climate Time-Series](https://doi.org/10.2139/ssrn.7263419)
- [PATSY: THE PULSED ACOUSTIC TELEMETRY SYSTEM](https://doi.org/10.25144/21996)
- [A Method for Cross-Domain Non-Linear Approximation of Heterogeneous Cognitive Feature Spaces Based on Intelligent Mining of HCI Subject UAM Telemetry](https://doi.org/10.3390/technologies0004751042)
- [Testing the VEMCO Positioning System: spatial distribution of the probability of location and the positioning error in a reservoir](https://doi.org/10.1186/2050-3385-2-1)
- [Position error in profiles retrieved from MIPAS observations with a 1-D algorithm](https://doi.org/10.5194/amt-6-419-2013)
- [Figure 6: Position error for six legs.](https://doi.org/10.7717/peerj-cs.2892/fig-6)
- [Figure 3: Position error for different Rk.](https://doi.org/10.7717/peerj-cs.3040/fig-3)
- [Figure 11: (A) The knee joint position tracking based on RAPDC. (B) Position error of knee.](https://doi.org/10.7717/peerj-cs.394/fig-11)
- [Figure 5: Position and attitude error norm dynamics.](https://doi.org/10.7717/peerj-cs.3976/fig-5)
- [Position Error in VMR Profiles Retrieved from MIPAS Observations with a 1-D Algorithm](https://openalex.org/W3033571199)
- [TBV Radar SLAM - trust but verify loop candidates supp1-3268040.mp4](https://doi.org/10.1109/lra.2023.3268040/mm1)
- [TOPOLOGICAL QUANTUM FIELD THEORIES AND GEOMETRY OF LOOP SPACES](https://doi.org/10.1142/9789814536622)
- [Analysis of the Impact of Positioning Errors and the Coherence Time on the Performance of a Millimeter-Wave Freehand Imaging System](https://doi.org/10.23919/eucap68105.2026.11612131)
- [Markov Chain based Method for In-Domain and Cross-Domain Sentiment Classification](https://doi.org/10.5220/0005636001270137)
- [CADMorph: Geometry‑Driven Parametric CAD Editing via a Plan–Generate–Verify Loop](https://doi.org/10.52202/085713-3352)
- [Domain decomposition method for simulating the cracking of cross-laminated timber structures](https://doi.org/10.70675/56cb7c0czb7f0z4585z9a5az3dbc17cf115a)
- [Figure 11: Position error.](https://doi.org/10.7717/peerj-cs.3040/fig-11)
- [Table 6: Contrasts (error rate) Simon × hand position.](https://doi.org/10.7717/peerj.15286/table-6)
- [A Cross-Domain Graph Learning Protocol for Single-Step Molecular Geometry Refinement](https://doi.org/10.1021/acs.jctc.6c01080.s001)
- [Enhanced Cross-Domain Projection Based Heterogeneous Domain Adaptation Method for Cross-Domain Fault Diagnosis](https://doi.org/10.1109/tim.2025.3619645)
- [An Integrated "Error-Free" Communication System](https://doi.org/10.1109/tset.1963.4337617)
- [Error Rate of PCM-FM Using Discriminator Detection](https://doi.org/10.1109/tset.1963.4337627)
- [Lithium-Ion Battery Prognostic Method with Domain Adaptation in Cross-Domain Conditions](https://doi.org/10.2139/ssrn.4311228)
- [Using Seismic Data to Verify 3D Geometry - Some New Approaches to Field QC](https://doi.org/10.3997/2214-4609.201407677)
- [Far field reconstruction from positioning errors affected plane-polar measurements: A SVD approach](https://doi.org/10.1109/iceaa.2015.7297099)
- [Cross-Domain Academic Paper Recommendation Method Using Master–Slave Knowledge Graphs](https://doi.org/10.2139/ssrn.4379234)
- [Cross-Domain Image Quality Assessment Method Based on Adaptive Similarity Domain Selection](https://doi.org/10.2139/ssrn.5210275)
