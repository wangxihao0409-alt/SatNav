# SatNav 相关工作与反证清单

robot trajectory winding number uncertainty

在线文献 81 条，人工背景资料 4 条，专利权项笔记 5 条。
联网请求成功 11/12 组。按来源链接去重，未合并不同版本。

同条文献命中三组关键词的有 0 条。零命中也不能推断新颖性。
命中只用于排序。核读原文，检查词语是否描述同一方法，尤其要排除电机绕组等歧义。

## 先读哪些文献

**绕向**　是否按指令同时核对多个内部点的有向绕数？

- [An Innovative Winding Number Method for Nonlinear Dynamical System Characterization](https://doi.org/10.3390/engproc2024076087)，命中 Winding Number

**缺测**　是否用误差界判断缺测段能否改变绕数？

- [An Adaptive Sampling Approach for Trajectories Based on the Concept of Error Ellipses](https://doi.org/10.1553/giscience2013s169)，命中 Error Ellipses
- [An adaptive approach for modelling the movement uncertainty in trajectory data based on the concept of error ellipses](https://doi.org/10.1080/13658816.2020.1828591)，命中 error ellipses
- [Quantification of Mars Entry Trajectory Uncertainty: Dynamic Adaptive Error Band Modeling and Multiscenario Performance Evaluation](https://doi.org/10.1109/jstars.2025.3594730)，命中 Trajectory Uncertainty

**补查**　是否仅从影响判定的区间补读中点，并在结论确定时停止？

- [An Adaptive Sampling Approach for Trajectories Based on the Concept of Error Ellipses](https://doi.org/10.1553/giscience2013s169)，命中 Adaptive Sampling
- [UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480)，命中 retransmission
- [Burst Retransmission of PCM Telemetry Data](https://doi.org/10.1109/taes.1966.4501865)，命中 Retransmission

## 候选点处置

- 绕向已有相邻工作线索，先排除单一模块的首创主张。
- 缺测已有相邻工作线索，先排除单一模块的首创主张。
- 补查已有相邻工作线索，先排除单一模块的首创主张。

优先检查以下跨特征文献，若全文将相同手段用于相同问题，应收缩候选点。
- [An Adaptive Sampling Approach for Trajectories Based on the Concept of Error Ellipses](https://doi.org/10.1553/giscience2013s169)

## 检索决策

### 第 1 轮

先查原问题、绕行覆盖及遥测缺失。

来源 | 查询 | 结果 | 新增 | 异常（含已恢复）
---|---|---|---:|---
OpenAlex | robot trajectory winding number uncertainty | ok | 8 | 无
Crossref | robot trajectory winding number uncertainty | ok | 8 | ['ReadTimeout']
OpenAlex | winding number coverage mobile robot | ok | 7 | 无
Crossref | winding number coverage mobile robot | ok | 8 | 无
OpenAlex | UAV trajectory analysis missing data | ok | 8 | 无
Crossref | UAV trajectory analysis missing data | ok | 6 | 无

本轮后，与领域相关的在线记录中各特征命中数为 绕向 1、缺测 1、补查 0。

### 第 2 轮

上一轮最少命中的是补查（0 条，并列按特征顺序）。补查同义词和重传机制。

来源 | 查询 | 结果 | 新增 | 异常（含已恢复）
---|---|---|---:|---
OpenAlex | adaptive sampling trajectory error ellipses | ok | 8 | 无
Crossref | adaptive sampling trajectory error ellipses | ok | 5 | ['ReadTimeout']
OpenAlex | selective retrieval flight data | ok | 8 | 无
Crossref | selective retrieval flight data | failed | 0 | ['ReadTimeout', 429]
OpenAlex | telemetry retransmission UAV | ok | 8 | 无
Crossref | telemetry retransmission UAV | ok | 7 | 无

本轮后，与领域相关的在线记录中各特征命中数为 绕向 1、缺测 7、补查 6。

## 论文与背景资料

每组特征 4 分，领域相关 3 分，标题与目标每个共同词 1 分。刀具切削、点云、泛函分析和电机标题减 12 分。分数不代表专利性。

文献 | 年份 | 命中原词 | 依据 | 检索来源
---|---|---|---|---
[An Adaptive Sampling Approach for Trajectories Based on the Concept of Error Ellipses](https://doi.org/10.1553/giscience2013s169) | 2013 | 缺测=Error Ellipses、补查=Adaptive Sampling | 标题与摘要 | OpenAlex, Crossref
[An adaptive approach for modelling the movement uncertainty in trajectory data based on the concept of error ellipses](https://doi.org/10.1080/13658816.2020.1828591) | 2020 | 缺测=error ellipses | 标题与摘要 | OpenAlex, Crossref
[Quantification of Mars Entry Trajectory Uncertainty: Dynamic Adaptive Error Band Modeling and Multiscenario Performance Evaluation](https://doi.org/10.1109/jstars.2025.3594730) | 2025 | 缺测=Trajectory Uncertainty | 标题与摘要 | OpenAlex
[An Innovative Winding Number Method for Nonlinear Dynamical System Characterization](https://doi.org/10.3390/engproc2024076087) | 2024 | 绕向=Winding Number | 标题与摘要 | OpenAlex
[A Modified Trajectory Error Modeling Method Integrating Moving Object Velocity and Trajectory Geometry](https://doi.org/10.1109/jstars.2025.3646151) | 2025 | 缺测=trajectory uncertainty | 标题与摘要 | OpenAlex
[UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480) | 2023 | 补查=retransmission | 仅标题 | Crossref
[A Spatiotemporal Trajectory Similarity Measurement Based on Error Ellipses and Stability](https://doi.org/10.1145/3638985.3639023) | 2023 | 缺测=Error Ellipses | 标题与摘要 | OpenAlex, Crossref
[Map-Assisted 3D Indoor Localization Using Crowd-Sensing-Based Trajectory Data and Error Ellipse-Enhanced Fusion](https://doi.org/10.3390/rs14184636) | 2022 | 缺测=Error Ellipse | 标题与摘要 | OpenAlex
[UNMANNED AERIAL VEHICLES TRAJECTORY ANALYSIS CONSIDERING MISSING DATA](https://doi.org/10.3846/transport.2019.8544) | 2019 | 缺测=MISSING DATA | 标题与摘要 | OpenAlex, Crossref
[Burst Retransmission of PCM Telemetry Data](https://doi.org/10.1109/taes.1966.4501865) | 1966 | 补查=Retransmission | 仅标题 | Crossref
[Radio modem for wireless communication systems with unmanned aerial vehicles based on software-defined radio technology](https://doi.org/10.18127/j20700814-202504-10) | 2025 | 补查=retransmission | 标题与摘要 | OpenAlex
[6.4 - A Study on Implementation of Network Based Telemetry System Using Retransmission](https://doi.org/10.5162/etc2016/6.4) | 2016 | 补查=Retransmission | 标题与摘要 | OpenAlex, Crossref
[Implementation of the Distributed Telemetry System Based on Retransmission](https://doi.org/10.9766/kimst.2014.17.6.821) | 2014 | 补查=Retransmission | 标题与摘要 | OpenAlex
[Probabilistic potential path trees](https://www.sciencedirect.com/science/article/abs/pii/S0966692312000804) | — | 缺测=potential path | 人工标签 | Seed
[Trajectory Planning for Winding Process of Small-Sized Motor Stator Winding Robot](https://doi.org/10.1007/978-981-32-9941-2_91) | 2019 | 待人工判断 | 仅标题 | Crossref
[Multi-Robot Trajectory Planning under Stochastic Uncertainty via Linearized Chance Constraints](https://doi.org/10.1109/cac67268.2025.11487591) | 2025 | 待人工判断 | 仅标题 | Crossref
[NURBS based trajectory generation for an industrial five axis needle winding robot](https://doi.org/10.1109/iccar.2018.8384640) | 2018 | 待人工判断 | 仅标题 | Crossref
[SURE: Safe Uncertainty-Aware Robot-Environment Interaction Using Trajectory Optimization supp1-3753844.mp4](https://doi.org/10.1109/lra.2026.3753844/mm1) | — | 待人工判断 | 仅标题 | Crossref
[Research on trajectory planning of robot automatic winding](https://doi.org/10.1117/12.2687089) | 2023 | 待人工判断 | 仅标题 | Crossref
[Winding Number](https://jeffe.cs.illinois.edu/teaching/comptop/2020/notes/02-winding-number.html) | — | 绕向=Winding Number | 人工标签 | Seed
[A New Trajectory Control of a Car-Like Wheeled Robot](https://doi.org/10.1115/imece2012-85455) | 2012 | 待人工判断 | 标题与摘要 | Crossref
[TRAJECTORY CONTROL OF A TWO-WHEELED ROBOT](https://doi.org/10.23860/thesis-peltier-michael-2012) | 2012 | 待人工判断 | 标题与摘要 | OpenAlex
[UTSM: A Trajectory Similarity Measure Considering Uncertainty Based on an Amended Ellipse Model](https://doi.org/10.3390/ijgi8110518) | 2019 | 待人工判断 | 标题与摘要 | OpenAlex
[A Walking Trajectory Tracking Control Based on Uncertainties Estimation for a Drilling Robot for Rockburst Prevention](https://doi.org/10.3390/machines12050298) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[Autonomous Navigation Trajectory Evaluation Method Based on Uncertainty Analysis](https://doi.org/10.3724/sp.j.1218.2013.00194) | 2013 | 待人工判断 | 仅标题 | Crossref
[Joint User Scheduling and UAV Trajectory Design for UAV-Aided Data Collection](https://doi.org/10.1007/978-981-96-5988-3_4) | 2025 | 待人工判断 | 仅标题 | Crossref
[Towards onsite, modular robotic carbon-fibre winding for an integrated ceiling structure](https://doi.org/10.1007/s41693-019-00019-3) | 2019 | 待人工判断 | 标题与摘要 | OpenAlex
[RACB: Riemannian metric learning and residual bridging for fixed-wing UAV trajectory imputation](https://doi.org/10.1016/j.ast.2026.114268) | 2026 | 待人工判断 | 仅标题 | OpenAlex
[UAV Trajectory Optimization for Time-Constrained Data Collection in UAV Monitoring Systems](https://doi.org/10.1109/globecom48099.2022.10001435) | 2022 | 待人工判断 | 仅标题 | Crossref
[Choosing Classification Thresholds for Mobile Robot Coverage](https://doi.org/10.1109/iros45743.2020.9340969) | 2020 | 待人工判断 | 仅标题 | Crossref
[Coverage path planning for mobile robot based on genetic algorithm](https://doi.org/10.1109/iweca.2014.6845726) | 2014 | 待人工判断 | 仅标题 | Crossref
[Towards simplicial coverage repair for mobile robot teams](https://doi.org/10.1109/robot.2010.5509808) | 2010 | 待人工判断 | 仅标题 | Crossref
[Viewport-Adaptive 360° Video Streaming via Stochastic Viewport Trajectory Sampling and Risk-Aware End-to-End Adaptation supp1-3735604.pdf](https://doi.org/10.1109/tbc.2026.3735604/mm1) | — | 待人工判断 | 仅标题 | Crossref
[Online Coverage by a Tethered Autonomous Mobile Robot in Planar Unknown Environments](https://doi.org/10.1109/tro.2014.2301534) | 2014 | 待人工判断 | 仅标题 | Crossref
[Deployment and Trajectory Optimization of UAVs: A Quantization Theory Approach](https://doi.org/10.1109/twc.2018.2878021) | 2018 | 待人工判断 | 标题与摘要 | OpenAlex
[Extended Target Adaptive Beamforming for ISAC: A Perspective of Predictive Error Ellipse](https://doi.org/10.1109/twc.2026.3652714) | 2026 | 缺测=Error Ellipse | 标题与摘要 | OpenAlex
[Proving the existence of loops in robot trajectories](https://doi.org/10.1177/0278364918808367) | 2018 | 待人工判断 | 标题与摘要 | OpenAlex
[Nonignorable Missing Data Mechanisms](https://doi.org/10.1201/b19428-10) | 2015 | 缺测=Missing Data | 仅标题 | Crossref
[UAV trajectory and radio resource optimization for cached UAV wireless networks : data driven learning approach](https://doi.org/10.14711/thesis-991013039829003412) | — | 待人工判断 | 仅标题 | Crossref
[Online Coverage by a Tethered Autonomous Mobile Robot in Planar Unknown Environments](https://doi.org/10.15607/rss.2013.ix.007) | 2013 | 待人工判断 | 仅标题 | Crossref
[Evaluating Trajectory Collision Probability through Adaptive Importance Sampling for Safe Motion Planning](https://doi.org/10.15607/rss.2017.xiii.068) | 2017 | 待人工判断 | 仅标题 | Crossref
[Research on Trajectory Error Motion of Manipulator and its Adaptive Evaluation Method](https://doi.org/10.2139/ssrn.4590570) | 2023 | 待人工判断 | 仅标题 | Crossref
[Goal oriented error estimation for adaptive sampling of PINNs](https://doi.org/10.2139/ssrn.6986551) | 2026 | 补查=adaptive sampling | 标题与摘要 | Crossref
[Terrain coverage of an unknown room by an autonomous mobile robot](https://doi.org/10.2172/196477) | 1995 | 待人工判断 | 标题与摘要 | Crossref
[Development of an Impregnation End-Effector with Fiber Tension Monitoring for Robotic Coreless Filament Winding](https://doi.org/10.3390/pr9050806) | 2021 | 待人工判断 | 标题与摘要 | OpenAlex
[Analysis and Comparison of Clothoid and Dubins Algorithms for UAV Trajectory Generation](https://doi.org/10.33915/etd.7059) | 2014 | 待人工判断 | 标题与摘要 | OpenAlex, Crossref
[Modernity and Muslims: Toward a Selective Retrieval](https://doi.org/10.35632/ajis.v28i1.345) | 2011 | 补查=Selective Retrieval | 标题与摘要 | OpenAlex
[Sensing Data Collection, UAV Trajectory Control, and Resource Allocation in UAV-Enabled Federated Learning Systems](https://doi.org/10.36227/techrxiv.173220828.85143330/v1) | 2024 | 待人工判断 | 标题与摘要 | Crossref
[MULTI-ROBOT COVERAGE WITH DYNAMIC COVERAGE INFORMATION COMPRESSION](https://doi.org/10.5220/0003538202360241) | 2011 | 待人工判断 | 标题与摘要 | OpenAlex
[Embodied AI in Mobile Robot Simulation with EyeSim: Coverage Path Planning with Large Language Models](https://doi.org/10.5220/0013455100003970) | 2025 | 待人工判断 | 仅标题 | Crossref
[YOLO-Based Pedestrian Trajectory Analysis for Zebra Crossing Safety and Suitability Evaluation Using UAV Data](https://doi.org/10.70609/g-tech.v10i1.8852) | 2026 | 待人工判断 | 标题与摘要 | Crossref
[Gas source localisation by constructing concentration gridmaps with a mobile robot](https://openalex.org/W1488017639) | 2003 | 待人工判断 | 标题与摘要 | OpenAlex
[A Data-Driven Framework For UAV Trajectory Prediction And Abnormal Motion Detection Using Remote ID Telemetry](https://openalex.org/W7222377968) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Investigation of active tension control in robotic coreless filament winding](https://openalex.org/W7242652176) | — | 待人工判断 | 标题与摘要 | OpenAlex
[FaB-Fly](https://arxiv.org/abs/2612.01211) | — | 待人工判断 | 人工标签 | Seed
[SatNav](https://arxiv.org/html/2609.31507%23S5) | — | 待人工判断 | 人工标签 | Seed
[Using publicly available flight data to analyze health disparities in aeromedical retrieval](https://doi.org/10.1002/emp2.12121) | 2020 | 待人工判断 | 标题与摘要 | OpenAlex
[Forensic Analysis of Drone and UAV Telemetry Logs](https://doi.org/10.1007/978-3-031-93511-4_9) | 2025 | 待人工判断 | 仅标题 | Crossref
[Sensors for Mobile Robots](https://doi.org/10.1007/978-3-642-41610-1_159-2) | 2022 | 待人工判断 | 仅标题 | OpenAlex
[A Survey on Spectrum Management for Unmanned Aerial Vehicles (UAVs)](https://doi.org/10.1109/access.2021.3138048) | 2021 | 待人工判断 | 标题与摘要 | OpenAlex
[A Survey of Channel Modeling for UAV Communications](https://doi.org/10.1109/comst.2018.2856587) | 2018 | 待人工判断 | 标题与摘要 | OpenAlex
[UAV-Assisted Data Collection for Internet of Things: A Survey](https://doi.org/10.1109/jiot.2022.3176903) | 2022 | 待人工判断 | 标题与摘要 | OpenAlex
[Resource-Performance Tradeoff Analysis for Mobile Robots](https://doi.org/10.1109/lra.2018.2803814) | 2018 | 待人工判断 | 标题与摘要 | OpenAlex
[Enhanced Query Data Recorder - A Next Generation Flight Recorder Built Around the iNET Standards](https://doi.org/10.21236/ada623756) | 2014 | 待人工判断 | 标题与摘要 | OpenAlex
[Cognitive Denial of Service (C-DoS): Exploiting Operator Trust via Telemetry Manipulation in UAV Ground Control Stations](https://doi.org/10.2139/ssrn.7114098) | 2026 | 待人工判断 | 标题与摘要 | Crossref
[Automating CapCom Using Mobile Agents and Robotic Assistants](https://doi.org/10.2514/6.2005-2659) | 2005 | 待人工判断 | 标题与摘要 | OpenAlex
[Investigation of Wind Effects on UAV Adaptive PID Based MPC Control System](https://doi.org/10.29019/enfoqueute.1032) | 2024 | 待人工判断 | 标题与摘要 | OpenAlex
[Analysis of Performance of 433 MHz Telemetry Devices for Data Transmission in Unmanned Aerial Vehicle (UAV)](https://doi.org/10.31227/osf.io/9bm5g) | 2020 | 待人工判断 | 标题与摘要 | Crossref
[ReconTraj4Drones: A Framework for the Reconstruction and Semantic Modeling of UAVs’ Trajectories on MovingPandas](https://doi.org/10.3390/app13010670) | 2023 | 待人工判断 | 标题与摘要 | OpenAlex
[Retractable Wireless Charging Windings for Inspection Robots](https://doi.org/10.3390/app15126530) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[A Survey on Machine-Learning Techniques for UAV-Based Communications](https://doi.org/10.3390/s19235170) | 2019 | 待人工判断 | 标题与摘要 | OpenAlex
[A Vulnerability Analysis of the SiK Telemetry Module in the Context of UAV Operation Disruption: A Case Study](https://doi.org/10.3390/s26237368) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Embedded Firmware Development for Flight Control, Telemetry, and Video Streaming for DIY UAV Research](https://doi.org/10.48550/arxiv.2607.23220) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[5.1 - Academic experiences with an 802.15.4 based telemetry system for UAV applications](https://doi.org/10.5162/etc2014/5.1) | 2014 | 待人工判断 | 仅标题 | Crossref
[5.4 - Multi-Band (Ku, C, Wideband - Satcom, Narrowband Satcom) Telemetry Test System for UAV Application](https://doi.org/10.5162/etc2016/5.4) | 2016 | 待人工判断 | 仅标题 | Crossref
[Comparison of MODIS 3 km and 10 km resolution aerosol optical depth retrievals over land with airborne sunphotometer measurements during ARCTAS summer 2008](https://doi.org/10.5194/acp-14-2015-2014) | 2014 | 待人工判断 | 标题与摘要 | OpenAlex
[Data and code for Selectivity and warning-time costs of missing-input tolerance in two insect-inspired looming detectors](https://doi.org/10.5281/zenodo.24152307) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Autonomous Surface Exploration for Mobile Robots](https://openalex.org/W2097189134) | 2011 | 待人工判断 | 仅标题 | OpenAlex
[A spatially variable light-frequency-selective component-based, airborne pushbroom imaging spectrometer for the water environment](https://openalex.org/W216278846) | 1993 | 待人工判断 | 标题与摘要 | OpenAlex
[Evaluation of on-line topological coverage path planning for mobile cleaning robots](https://openalex.org/W2786809553) | 2014 | 待人工判断 | 仅标题 | OpenAlex
[Figure 2—source data 1. Copy number estimation used for the geo-climatic associations and GWASs.](https://doi.org/10.7554/elife.15716.010) | — | 待人工判断 | 仅标题 | Crossref
[Asynchronous error event sampling: an adaptive importance sampling technique for fast measurement of low error rates in digital communication systems](https://doi.org/10.1109/milcom.1998.726961) | — | 待人工判断 | 仅标题 | Crossref
[Retrieval-Augmented Generation with Graphs (GraphRAG)](https://doi.org/10.48550/arxiv.2501.00309) | 2025 | 待人工判断 | 标题与摘要 | OpenAlex
[Retrieval-Augmented Reliability-Aware Selective Inference for Visual Classification](https://doi.org/10.55708/js0509001) | 2026 | 待人工判断 | 标题与摘要 | OpenAlex
[Simulation Study on the Cutting Trajectory of Ball-End Tools Based on Winding Number](https://doi.org/10.2139/ssrn.4775108) | 2024 | 绕向=Winding Number | 仅标题 | Crossref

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

- 绕向（命中 1） [Google Patents](https://patents.google.com/?q=winding+number+homotopy+trajectory+UAV)
- 补查（命中 6） [Google Patents](https://patents.google.com/?q=adaptive+sampling+trajectory+error+ellipses+UAV)
- 缺测（命中 7） [Google Patents](https://patents.google.com/?q=trajectory+missing+data+error+ellipses+UAV)
- [robot trajectory winding number uncertainty](https://patents.google.com/?q=robot+trajectory+winding+number+uncertainty)
- [无人机 航迹 丢帧 按需补传 绕行](https://patents.google.com/?q=%E6%97%A0%E4%BA%BA%E6%9C%BA+%E8%88%AA%E8%BF%B9+%E4%B8%A2%E5%B8%A7+%E6%8C%89%E9%9C%80%E8%A1%A5%E4%BC%A0+%E7%BB%95%E8%A1%8C)
- [无人机 巡检 不确定 复查 轨迹](https://patents.google.com/?q=%E6%97%A0%E4%BA%BA%E6%9C%BA+%E5%B7%A1%E6%A3%80+%E4%B8%8D%E7%A1%AE%E5%AE%9A+%E5%A4%8D%E6%9F%A5+%E8%BD%A8%E8%BF%B9)

逐篇核对在先公开日期、技术条件及其因果关系。若单篇完整披露，撤回候选点。若能由多篇直接组合，记录创造性风险。对缺测组比较固定间隔、全量和按需补查。