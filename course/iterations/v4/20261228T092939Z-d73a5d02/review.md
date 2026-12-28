# 离线复核

来源目录 20261228T092646Z-23597451。未发起网络请求。下文请求和分轮命中数均沿用原检索记录。仅在原摘要命中基础上重查标题并调整领域权重。

特征 | 原领域命中 | 修正后
---|---:|---:
绕向|1|0
缺测|1|3
补查|0|3

[逐条差异](diff.json) · [原始输入](input.json)

---
# SatNav 相关工作与反证清单

UAV boundary inspection winding number trajectory uncertainty

在线文献 75 条，人工背景资料 4 条，专利权项笔记 5 条。
联网请求成功 10/12 组。按来源链接去重，未合并不同版本。

同条文献命中三组关键词的有 0 条。零命中也不能推断新颖性。
命中只用于排序。核读原文，检查词语是否描述同一方法，尤其要排除电机绕组等歧义。

## 先读哪些文献

**绕向**　是否按指令同时核对多个内部点的有向绕数？

当前检索没有领域内候选。建议改查 winding number homotopy trajectory。

**缺测**　是否用误差界判断缺测段能否改变绕数？

- [Uncertainty-Calibrated UAV Trajectory Prediction for Beam Management in UAV-Assisted ISAC Scenarios](https://doi.org/10.3390/drones10060434)，命中 trajectory uncertainty
- [Adaptive Coordinate Gap Interpolation (ACGI): a Threshold-based Algorithm for Trajectory Reconstruction from Sparse GPS Mobility Data](https://doi.org/10.1109/icitee71123.2026.11831745)，命中 Gap Interpolation
- [UNMANNED AERIAL VEHICLES TRAJECTORY ANALYSIS CONSIDERING MISSING DATA](https://doi.org/10.3846/transport.2019.8544)，命中 MISSING DATA

**补查**　是否仅从影响判定的区间补读中点，并在结论确定时停止？

- [UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480)，命中 retransmission
- [Burst Retransmission of PCM Telemetry Data](https://doi.org/10.1109/taes.1966.4501865)，命中 Retransmission
- [6.4 - A Study on Implementation of Network Based Telemetry System Using Retransmission](https://doi.org/10.5162/etc2016/6.4)，命中 Retransmission

## 候选点处置

- 缺测已有相邻工作线索，先排除单一模块的首创主张。
- 补查已有相邻工作线索，先排除单一模块的首创主张。
- 暂无领域内多标签文献。继续补查组合技术与引用链，不能认定创新成立。

## 检索决策

### 第 1 轮

先查原问题、绕行覆盖及遥测缺失。

来源 | 查询 | 结果 | 新增 | 异常（含已恢复）
---|---|---|---:|---
OpenAlex | UAV boundary inspection winding number trajectory uncertainty | ok | 8 | 无
Crossref | UAV boundary inspection winding number trajectory uncertainty | ok | 8 | 无
OpenAlex | robot winding number coverage | ok | 7 | 无
Crossref | robot winding number coverage | ok | 8 | 无
OpenAlex | UAV trajectory telemetry missing data | ok | 8 | 无
Crossref | UAV trajectory telemetry missing data | ok | 8 | ['ReadTimeout']

本轮后，与领域相关的在线记录中各特征命中数为 绕向 1、缺测 1、补查 0。

### 第 2 轮

上一轮最少命中的是补查（0 条，并列按特征顺序）。补查同义词和重传机制。

来源 | 查询 | 结果 | 新增 | 异常（含已恢复）
---|---|---|---:|---
OpenAlex | adaptive sampling trajectory reconstruction GPS | ok | 8 | 无
Crossref | adaptive sampling trajectory reconstruction GPS | failed | 0 | ['ReadTimeout', 'ReadTimeout']
OpenAlex | UAV boundary inspection winding number trajectory uncertainty adaptive sampling trajectory reconstruction GPS | ok | 5 | 无
Crossref | UAV boundary inspection winding number trajectory uncertainty adaptive sampling trajectory reconstruction GPS | failed | 0 | [429, 429]
OpenAlex | selective retransmission UAV telemetry trajectory | ok | 8 | 无
Crossref | selective retransmission UAV telemetry trajectory | ok | 7 | 无

本轮后，与领域相关的在线记录中各特征命中数为 绕向 1、缺测 1、补查 0。

## 论文与背景资料

每组特征 4 分，领域相关 3 分，标题与目标每个共同词 1 分。刀具切削、点云、泛函分析和电机标题减 12 分。分数不代表专利性。

文献 | 年份 | 命中原词 | 依据 | 检索来源
---|---|---|---|---
[Uncertainty-Calibrated UAV Trajectory Prediction for Beam Management in UAV-Assisted ISAC Scenarios](https://doi.org/10.3390/drones10060434) | 2026 | 缺测=trajectory uncertainty | 标题与摘要 | Crossref
[UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480) | 2023 | 补查=retransmission | 仅标题 | Crossref
[Adaptive Coordinate Gap Interpolation (ACGI): a Threshold-based Algorithm for Trajectory Reconstruction from Sparse GPS Mobility Data](https://doi.org/10.1109/icitee71123.2026.11831745) | 2026 | 缺测=Gap Interpolation | 标题与摘要 | OpenAlex
[UNMANNED AERIAL VEHICLES TRAJECTORY ANALYSIS CONSIDERING MISSING DATA](https://doi.org/10.3846/transport.2019.8544) | 2019 | 缺测=MISSING DATA | 标题与摘要 | OpenAlex
[Burst Retransmission of PCM Telemetry Data](https://doi.org/10.1109/taes.1966.4501865) | 1966 | 补查=Retransmission | 仅标题 | Crossref
[6.4 - A Study on Implementation of Network Based Telemetry System Using Retransmission](https://doi.org/10.5162/etc2016/6.4) | 2016 | 补查=Retransmission | 仅标题 | Crossref
[Probabilistic potential path trees](https://www.sciencedirect.com/science/article/abs/pii/S0966692312000804) | — | 缺测=potential path | 人工标签 | Seed
[Linking number (L; topological winding number, α)](https://doi.org/10.1002/9783527678679.dg06867) | 2015 | 绕向=winding number | 仅标题 | Crossref
[Angles, Logarithms, and the Winding Number](https://doi.org/10.1017/9781108505468.010) | 2018 | 绕向=Winding Number | 仅标题 | Crossref
[Angles, logarithms, and the winding number](https://doi.org/10.1017/cbo9781139171632.009) | 1983 | 绕向=winding number | 仅标题 | Crossref
[The winding number](https://doi.org/10.1090/stml/076/03) | 2015 | 绕向=winding number | 仅标题 | Crossref
[Integrals and the winding number](https://doi.org/10.1090/stml/076/05) | 2015 | 绕向=winding number | 仅标题 | Crossref
[Three-Dimensional Trajectory Design for Post-disaster UAV Video Inspection](https://doi.org/10.1109/globecom46510.2021.9685720) | 2021 | 待人工判断 | 仅标题 | Crossref
[Research on UAV power inspection trajectory optimization algorithm](https://doi.org/10.1109/icbase59196.2023.10303154) | 2023 | 待人工判断 | 仅标题 | Crossref
[Cross-Boundary Covert UAV Task Offloading: Risk-Aware Trajectory and Scheduling supp1-3745408.pdf](https://doi.org/10.1109/tmc.2026.3745408/mm1) | — | 待人工判断 | 仅标题 | Crossref
[Winding Time Reduction in Robotized Filament Winding: Winding Trajectory Planning by Die Boundary Offsetting](https://doi.org/10.1115/detc2005-85540) | 2005 | 待人工判断 | 仅标题 | Crossref
[LiDAR-equipped UAV trajectory planning for quay crane's beam inspection](https://doi.org/10.22541/au.165069186.63725506/v1) | 2022 | 待人工判断 | 标题与摘要 | Crossref
[Uncertainty Quantification of Expected Time-of-Arrival in UAV Flight Trajectory](https://doi.org/10.2514/6.2021-2380) | 2021 | 待人工判断 | 仅标题 | Crossref
[Winding Number](https://jeffe.cs.illinois.edu/teaching/comptop/2020/notes/02-winding-number.html) | — | 绕向=Winding Number | 人工标签 | Seed
[Joint User Scheduling and UAV Trajectory Design for UAV-Aided Data Collection](https://doi.org/10.1007/978-981-96-5988-3_4) | 2025 | 待人工判断 | 仅标题 | Crossref
[Joint Directional Antenna Orientation and UAV Trajectory Design in UAV-Enabled Networks](https://doi.org/10.1007/978-981-96-5988-3_9) | 2025 | 待人工判断 | 仅标题 | Crossref
[RACB: Riemannian metric learning and residual bridging for fixed-wing UAV trajectory imputation](https://doi.org/10.1016/j.ast.2026.114268) | 2026 | 待人工判断 | 仅标题 | OpenAlex
[MSMU-SST-CO and MSMU-UAV-CO: A Dataset Family for Selective Subtask Offloading and Swarm-Trajectory-Aware UAV MEC](https://doi.org/10.1109/aidml70736.2026.11749120) | 2026 | 待人工判断 | 仅标题 | Crossref
[UAV Trajectory Optimization for Time-Constrained Data Collection in UAV Monitoring Systems](https://doi.org/10.1109/globecom48099.2022.10001435) | 2022 | 待人工判断 | 仅标题 | Crossref
[Foundation Models for Trajectory-based UAV Location Integrity Checks](https://doi.org/10.1145/3847193.3847994) | 2026 | 待人工判断 | 仅标题 | Crossref
[UAV trajectory and radio resource optimization for cached UAV wireless networks : data driven learning approach](https://doi.org/10.14711/thesis-991013039829003412) | — | 待人工判断 | 仅标题 | Crossref
[3-Dimensional Trajectory Optimization for UAV-Based Post-Disaster Data Collection](https://doi.org/10.20944/preprints202504.0609.v1) | 2025 | 待人工判断 | 标题与摘要 | Crossref
[Fixed-Wing UAV Task Allocation and Base-Return Trajectory Planning via K–β Energy Reformulation](https://doi.org/10.3390/drones10120942) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[A Non-Geodesic Trajectory Design Method and Its Post-Processing for Robotic Filament Winding of Composite Tee Pipes](https://doi.org/10.3390/ma14040847) | 2021 | 待人工判断 | 标题与摘要 | OpenAlex
[Sensing Data Collection, UAV Trajectory Control, and Resource Allocation in UAV-Enabled Federated Learning Systems](https://doi.org/10.36227/techrxiv.173220828.85143330/v1) | 2024 | 待人工判断 | 标题与摘要 | Crossref
[Figure 1: UAV trajectory planning.](https://doi.org/10.7717/peerjcs.1759/fig-1) | — | 待人工判断 | 仅标题 | Crossref
[A Data-Driven Framework For UAV Trajectory Prediction And Abnormal Motion Detection Using Remote ID Telemetry](https://openalex.org/W7222377968) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Attack Detection and Security Control for UAVs Against Attacks on Desired Trajectory](https://doi.org/10.1007/s10846-024-02086-3) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[Deep learning-based wind estimation from multirotor UAV telemetry](https://doi.org/10.1016/j.ast.2026.112184) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Enhanced trajectory reconstruction from sparse and noisy GPS data: A progressive chunked transformer approach](https://doi.org/10.1016/j.commtr.2025.100200) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[A short review on recent advances in automated fiber placement and filament winding technologies](https://doi.org/10.1016/j.compositesb.2024.111843) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[A novel and flexible path planning algorithm for robotic filament winding of non-axisymmetric tubular structures](https://doi.org/10.1016/j.compstruct.2025.119647) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[Overview of inspection and evaluation technologies for highway bridges](https://doi.org/10.1016/j.jtte.2026.10.001) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Reliable and Efficient Data Collection in UAV-Based IoT Networks](https://doi.org/10.1109/comst.2025.3550274) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[The multi-robot coverage problem for optimal coordinated search with an unknown number of robots](https://doi.org/10.1109/icra.2011.5979995) | 2011 | 待人工判断 | 仅标题 | Crossref
[Building real-world trajectory warehouses](https://doi.org/10.1145/1626536.1626539) | 2008 | 待人工判断 | 标题与摘要 | OpenAlex
[DeepSneak: User GPS Trajectory Reconstruction from Federated Route Recommendation Models](https://doi.org/10.1145/3670412) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[Fully Sampled Trajectory Reconstruction for Manned Container Trucks in Mixed Traffic Flow at Ports](https://doi.org/10.1177/03611981261468746) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Winding fibre thread for 3D concrete robotic printing](https://doi.org/10.1201/9781003658641-117) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[Analysis of Performance of 433 MHz Telemetry Devices for Data Transmission in Unmanned Aerial Vehicle (UAV)](https://doi.org/10.31227/osf.io/9bm5g) | 2020 | 待人工判断 | 标题与摘要 | Crossref
[Retractable Wireless Charging Windings for Inspection Robots](https://doi.org/10.3390/app15126530) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[A Comprehensive Review of UAV Formation Control from a Mission-Driven Perspective](https://doi.org/10.3390/drones10040278) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Advances in Trajectory Prediction for High-Speed UAVs: A Review](https://doi.org/10.3390/drones10070553) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[A Study of the Data Security Attack and Defense Pattern in a Centralized UAV–Cloud Architecture](https://doi.org/10.3390/drones7050289) | 2023 | 待人工判断 | 标题与摘要 | OpenAlex
[A Survey on Unauthorized UAV Threats to Smart Farming](https://doi.org/10.3390/drones9040251) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[AI-Enhanced Intrusion Detection for UAV Systems: A Taxonomy and Comparative Review](https://doi.org/10.3390/drones9100682) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[Validation of a Fuzzy Wind Resistance Risk Index for UAV Energy Consumption Using Telemetry Data](https://doi.org/10.3390/engproc2025113028) | 2025 | 待人工判断 | 仅标题 | Crossref
[A Comprehensive Review of UAV-UGV Collaboration: Advancements and Challenges](https://doi.org/10.3390/jsan13060081) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[Material Monitoring of a Composite Dome Pavilion Made by Robotic Coreless Filament Winding](https://doi.org/10.3390/ma14195509) | 2021 | 待人工判断 | 标题与摘要 | OpenAlex
[V-Spline: An Adaptive Smoothing Spline for Trajectory Reconstruction](https://doi.org/10.3390/s21093215) | 2021 | 待人工判断 | 标题与摘要 | OpenAlex
[Indoor Mapping of Magnetic Fields Using UAV Equipped with Fluxgate Magnetometer](https://doi.org/10.3390/s21124191) | 2021 | 待人工判断 | 标题与摘要 | OpenAlex
[Inspection of Floating Offshore Wind Turbines Using Multi-Rotor Unmanned Aerial Vehicles: Literature Review and Trends](https://doi.org/10.3390/s24030911) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[A Lightweight Zero-Trust-Based Authentication Framework for UAV Systems](https://doi.org/10.3390/s26134161) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Tethered UAV Autonomous Knotting on Environmental Structures for Transport](https://doi.org/10.34133/cbsystems.0450) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[Data-driven Anomaly Detection for Quadcopter UAV Indoor Flight Platform](https://doi.org/10.36001/phmap.2025.v5i1.4502) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[UAV-CAS: A Calibrated Digital-Twin Dataset for Intrusion Detection in UAV Swarm Networks](https://doi.org/10.48550/arxiv.2606.17845) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[TGTV: Interpretable Multivariate Time-Series Anomaly Detection in UAV Telemetry](https://doi.org/10.48550/arxiv.2610.38106) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Experimental Performance Analysis of Sorting Algorithms on UAV Telemetry Data](https://doi.org/10.51534/tiha.1918222) | 2026 | 待人工判断 | 标题与摘要 | Crossref
[A Framework for Trajectory Data Warehousing](https://openalex.org/W2253556635) | 2008 | 待人工判断 | 标题与摘要 | OpenAlex
[Design and Evaluation of a Fixed-Pitch Multirotor UAV with a Nonlinear Control Strategy](https://openalex.org/W2611485712) | 2013 | 待人工判断 | 标题与摘要 | OpenAlex
[Simulation and Control Architecture for Autonomous UAV Missions to Oceanic Sensor Buoys](https://openalex.org/W7236986401) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[A Covert Physical-Layer Communication Channel in UAV Systems](https://openalex.org/W7250480424) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[FaB-Fly](https://arxiv.org/abs/2612.01211) | — | 待人工判断 | 人工标签 | Seed
[SatNav](https://arxiv.org/html/2609.31507%23S5) | — | 待人工判断 | 人工标签 | Seed
[A Survey on Spectrum Management for Unmanned Aerial Vehicles (UAVs)](https://doi.org/10.1109/access.2021.3138048) | 2021 | 待人工判断 | 标题与摘要 | OpenAlex
[MULTI-ROBOT COVERAGE WITH DYNAMIC COVERAGE INFORMATION COMPRESSION](https://doi.org/10.5220/0003538202360241) | 2011 | 待人工判断 | 标题与摘要 | OpenAlex
[Inference and Characterization of Planar Trajectories](https://openalex.org/W2888684704) | 2018 | 待人工判断 | 标题与摘要 | OpenAlex
[Winding Pattern Planning and Control of a Filament Winding Machine for Gas-Cylinders](https://doi.org/10.3390/machines11060635) | 2023 | 待人工判断 | 标题与摘要 | OpenAlex
[Supplemental Information 1: Coverage across each chloroplast assembly, number are number of reads](https://doi.org/10.7717/peerj.10886/supp-1) | — | 待人工判断 | 仅标题 | Crossref
[Functional observability and subspace reconstruction in nonlinear systems](https://doi.org/10.1103/physrevresearch.4.043195) | 2022 | 待人工判断 | 标题与摘要 | OpenAlex
[Stochastic Poisson Surface Reconstruction](https://doi.org/10.1145/3550454.3555441) | 2022 | 待人工判断 | 标题与摘要 | OpenAlex
[Simulation Study on the Cutting Trajectory of Ball-End Tools Based on Winding Number](https://doi.org/10.2139/ssrn.4775108) | 2024 | 绕向=Winding Number | 仅标题 | Crossref
[The winding number in functional analysis](https://doi.org/10.1090/stml/076/07) | 2015 | 绕向=winding number | 仅标题 | Crossref
[Globally Consistent Normal Orientation for Point Clouds by Regularizing the Winding-Number Field](https://doi.org/10.1145/3592129) | 2023 | 绕向=winding number | 标题与摘要 | OpenAlex

## 专利反证表

以下是手工核读的指定权项或片段的摘要，随代码提供。脚本只生成补充检索链接，不自动抓取新专利。

公开号与权项 | 已公开内容 | 下一步核对
---|---|---
[CN114095130B](https://patents.google.com/patent/CN114095130B/zh#claims) 权利要求 1 | 地面站检测丢失数据包并请求重传。机端缓存无对应包时停止请求并处理丢帧。 | 已知有条件重传。核查是否由多参考点绕数的不确定性选择日志时间戳。
[CN112180955B](https://patents.google.com/patent/CN112180955B/zh#claims) 权利要求 1 | 首次巡检无法判断时标记疑似点，利用位姿和巡检点编号重规划局部航线并再次拍照。 | 已知反馈触发复查。区分再次飞行拍照与读取既存位置记录。
[CN112823323A](https://patents.google.com/patent/CN112823323A/zh#claims) 权利要求 1 | 平台按巡检区域和航线下发任务，取得图像并分析隐患。 | 核查其余权项是否涉及航迹完整性判定。
[US11532125B2](https://patents.google.com/patent/US11532125B2/en#claims) Claim 1 | 根据视锥和三维包围盒安排测量点，再规划覆盖航线。 | 规划测量点与事后核对航迹目的不同，继续检查覆盖判定步骤。
[US20200236174A1](https://patents.google.com/patent/US20200236174A1/en#claims) Claim 1（开头） | 设备接收飞行数据和带有飞行标识及请求方信息的请求，识别请求方角色。 | 飞行数据请求是已知手段，需阅读全文核实请求粒度与触发依据。

## 下一步

- 补查（命中 0） [Google Patents](https://patents.google.com/?q=adaptive+sampling+trajectory+error+ellipses+UAV)
- 绕向（命中 1） [Google Patents](https://patents.google.com/?q=winding+number+homotopy+trajectory+UAV)
- 缺测（命中 1） [Google Patents](https://patents.google.com/?q=trajectory+missing+data+error+ellipses+UAV)
- [UAV boundary inspection winding number trajectory uncertainty](https://patents.google.com/?q=UAV+boundary+inspection+winding+number+trajectory+uncertainty)
- [无人机 航迹 丢帧 按需补传 绕行](https://patents.google.com/?q=%E6%97%A0%E4%BA%BA%E6%9C%BA+%E8%88%AA%E8%BF%B9+%E4%B8%A2%E5%B8%A7+%E6%8C%89%E9%9C%80%E8%A1%A5%E4%BC%A0+%E7%BB%95%E8%A1%8C)
- [无人机 巡检 不确定 复查 轨迹](https://patents.google.com/?q=%E6%97%A0%E4%BA%BA%E6%9C%BA+%E5%B7%A1%E6%A3%80+%E4%B8%8D%E7%A1%AE%E5%AE%9A+%E5%A4%8D%E6%9F%A5+%E8%BD%A8%E8%BF%B9)

逐篇核对在先公开日期、技术条件及其因果关系。若单篇完整披露，撤回候选点。若能由多篇直接组合，记录创造性风险。对缺测组比较固定间隔、全量和按需补查。