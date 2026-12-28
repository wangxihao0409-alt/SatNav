# SatNav 本地语义复核

候选论文 81 条，原始列表不含人工种子。本地 MiniLM 只编码英文标题与问题。相似度用于分配阅读顺序，不能判定技术披露。

## 固定集对比

排序 | 前十优先阅读条数 | 前十精确率 | 前十召回率
---|---:|---:|---:
原始排序 | 7 | 70.0% | 46.7%
语义排序 | 6 | 60.0% | 40.0%
融合排序 | 9 | 90.0% | 60.0%

标签按题名预先划分，属于开发集。实际新颖性还需核读正文与权利要求。

## 按研究问题分读

各问题单独取最相近的两篇，避免综合排序挤掉少见的技术方向。

**回路核验**　Verify that a robot completed a loop around an object under bounded position uncertainty

- [Proving the existence of loops in robot trajectories](https://doi.org/10.1177/0278364918808367)，相似度 0.684
- [A Walking Trajectory Tracking Control Based on Uncertainties Estimation for a Drilling Robot for Rockburst Prevention](https://doi.org/10.3390/machines12050298)，相似度 0.484

**缺测重建**　Recover missing GPS samples and reconstruct incomplete drone flight paths

- [UNMANNED AERIAL VEHICLES TRAJECTORY ANALYSIS CONSIDERING MISSING DATA](https://doi.org/10.3846/transport.2019.8544)，相似度 0.690
- [Forensic Analysis of Drone and UAV Telemetry Logs](https://doi.org/10.1007/978-3-031-93511-4_9)，相似度 0.492

**误差控制**　Adaptive sampling based on trajectory uncertainty and geometric error bounds

- [An Adaptive Sampling Approach for Trajectories Based on the Concept of Error Ellipses](https://doi.org/10.1553/giscience2013s169)，相似度 0.810
- [An adaptive approach for modelling the movement uncertainty in trajectory data based on the concept of error ellipses](https://doi.org/10.1080/13658816.2020.1828591)，相似度 0.664

**补传**　On demand transmission of lost telemetry packets and flight log data

- [Burst Retransmission of PCM Telemetry Data](https://doi.org/10.1109/taes.1966.4501865)，相似度 0.582
- [Implementation of the Distributed Telemetry System Based on Retransmission](https://doi.org/10.9766/kimst.2014.17.6.821)，相似度 0.535

## 融合排序

融合名次 | 原名次 | 语义名次 | 最接近的问题 | 论文
---:|---:|---:|---|---
1|1|1|误差控制|[An Adaptive Sampling Approach for Trajectories Based on the Concept of Error Ellipses](https://doi.org/10.1553/giscience2013s169)
2|2|4|误差控制|[An adaptive approach for modelling the movement uncertainty in trajectory data based on the concept of error ellipses](https://doi.org/10.1080/13658816.2020.1828591)
3|9|2|缺测重建|[UNMANNED AERIAL VEHICLES TRAJECTORY ANALYSIS CONSIDERING MISSING DATA](https://doi.org/10.3846/transport.2019.8544)
4|3|10|误差控制|[Quantification of Mars Entry Trajectory Uncertainty: Dynamic Adaptive Error Band Modeling and Multiscenario Performance Evaluation](https://doi.org/10.1109/jstars.2025.3594730)
5|5|13|误差控制|[A Modified Trajectory Error Modeling Method Integrating Moving Object Velocity and Trajectory Geometry](https://doi.org/10.1109/jstars.2025.3646151)
6|10|7|补传|[Burst Retransmission of PCM Telemetry Data](https://doi.org/10.1109/taes.1966.4501865)
7|35|3|回路核验|[Proving the existence of loops in robot trajectories](https://doi.org/10.1177/0278364918808367)
8|7|14|误差控制|[A Spatiotemporal Trajectory Similarity Measurement Based on Error Ellipses and Stability](https://doi.org/10.1145/3638985.3639023)
9|23|5|误差控制|[Autonomous Navigation Trajectory Evaluation Method Based on Uncertainty Analysis](https://doi.org/10.3724/sp.j.1218.2013.00194)
10|6|21|缺测重建|[UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480)
11|15|9|误差控制|[Multi-Robot Trajectory Planning under Stochastic Uncertainty via Linearized Chance Constraints](https://doi.org/10.1109/cac67268.2025.11487591)
12|13|11|补传|[Implementation of the Distributed Telemetry System Based on Retransmission](https://doi.org/10.9766/kimst.2014.17.6.821)
13|4|75|回路核验|[An Innovative Winding Number Method for Nonlinear Dynamical System Characterization](https://doi.org/10.3390/engproc2024076087)
14|41|6|误差控制|[Goal oriented error estimation for adaptive sampling of PINNs](https://doi.org/10.2139/ssrn.6986551)
15|12|17|补传|[6.4 - A Study on Implementation of Network Based Telemetry System Using Retransmission](https://doi.org/10.5162/etc2016/6.4)
16|8|32|误差控制|[Map-Assisted 3D Indoor Localization Using Crowd-Sensing-Based Trajectory Data and Error Ellipse-Enhanced Fusion](https://doi.org/10.3390/rs14184636)
17|21|12|误差控制|[UTSM: A Trajectory Similarity Measure Considering Uncertainty Based on an Amended Ellipse Model](https://doi.org/10.3390/ijgi8110518)
18|39|8|误差控制|[Evaluating Trajectory Collision Probability through Adaptive Importance Sampling for Safe Motion Planning](https://doi.org/10.15607/rss.2017.xiii.068)
19|17|20|回路核验|[SURE: Safe Uncertainty-Aware Robot-Environment Interaction Using Trajectory Optimization supp1-3753844.mp4](https://doi.org/10.1109/lra.2026.3753844/mm1)
20|22|19|回路核验|[A Walking Trajectory Tracking Control Based on Uncertainties Estimation for a Drilling Robot for Rockburst Prevention](https://doi.org/10.3390/machines12050298)
21|26|18|缺测重建|[RACB: Riemannian metric learning and residual bridging for fixed-wing UAV trajectory imputation](https://doi.org/10.1016/j.ast.2026.114268)
22|11|67|缺测重建|[Radio modem for wireless communication systems with unmanned aerial vehicles based on software-defined radio technology](https://doi.org/10.18127/j20700814-202504-10)
23|40|15|误差控制|[Research on Trajectory Error Motion of Manipulator and its Adaptive Evaluation Method](https://doi.org/10.2139/ssrn.4590570)
24|27|22|误差控制|[UAV Trajectory Optimization for Time-Constrained Data Collection in UAV Monitoring Systems](https://doi.org/10.1109/globecom48099.2022.10001435)
25|24|25|缺测重建|[Joint User Scheduling and UAV Trajectory Design for UAV-Aided Data Collection](https://doi.org/10.1007/978-981-96-5988-3_4)
26|14|64|回路核验|[Trajectory Planning for Winding Process of Small-Sized Motor Stator Winding Robot](https://doi.org/10.1007/978-981-32-9941-2_91)
27|54|16|补传|[Forensic Analysis of Drone and UAV Telemetry Logs](https://doi.org/10.1007/978-3-031-93511-4_9)
28|16|56|回路核验|[NURBS based trajectory generation for an industrial five axis needle winding robot](https://doi.org/10.1109/iccar.2018.8384640)
29|18|46|回路核验|[Research on trajectory planning of robot automatic winding](https://doi.org/10.1117/12.2687089)
30|31|27|误差控制|[Viewport-Adaptive 360° Video Streaming via Stochastic Viewport Trajectory Sampling and Risk-Aware End-to-End Adaptation supp1-3735604.pdf](https://doi.org/10.1109/tbc.2026.3735604/mm1)
31|19|57|回路核验|[A New Trajectory Control of a Car-Like Wheeled Robot](https://doi.org/10.1115/imece2012-85455)
32|20|62|回路核验|[TRAJECTORY CONTROL OF A TWO-WHEELED ROBOT](https://doi.org/10.23860/thesis-peltier-michael-2012)
33|36|34|缺测重建|[Nonignorable Missing Data Mechanisms](https://doi.org/10.1201/b19428-10)
34|64|23|补传|[Analysis of Performance of 433 MHz Telemetry Devices for Data Transmission in Unmanned Aerial Vehicle (UAV)](https://doi.org/10.31227/osf.io/9bm5g)
35|65|24|缺测重建|[ReconTraj4Drones: A Framework for the Reconstruction and Semantic Modeling of UAVs’ Trajectories on MovingPandas](https://doi.org/10.3390/app13010670)
36|37|37|误差控制|[UAV trajectory and radio resource optimization for cached UAV wireless networks : data driven learning approach](https://doi.org/10.14711/thesis-991013039829003412)
37|28|54|回路核验|[Choosing Classification Thresholds for Mobile Robot Coverage](https://doi.org/10.1109/iros45743.2020.9340969)
38|53|29|补传|[Using publicly available flight data to analyze health disparities in aeromedical retrieval](https://doi.org/10.1002/emp2.12121)
39|25|72|回路核验|[Towards onsite, modular robotic carbon-fibre winding for an integrated ceiling structure](https://doi.org/10.1007/s41693-019-00019-3)
40|51|31|缺测重建|[A Data-Driven Framework For UAV Trajectory Prediction And Abnormal Motion Detection Using Remote ID Telemetry](https://openalex.org/W7222377968)
41|33|47|误差控制|[Deployment and Trajectory Optimization of UAVs: A Quantization Theory Approach](https://doi.org/10.1109/twc.2018.2878021)
42|68|26|补传|[A Vulnerability Analysis of the SiK Telemetry Module in the Context of UAV Operation Disruption: A Case Study](https://doi.org/10.3390/s26237368)
43|60|28|补传|[Enhanced Query Data Recorder - A Next Generation Flight Recorder Built Around the iNET Standards](https://doi.org/10.21236/ada623756)
44|32|51|误差控制|[Online Coverage by a Tethered Autonomous Mobile Robot in Planar Unknown Environments](https://doi.org/10.1109/tro.2014.2301534)
45|58|30|补传|[UAV-Assisted Data Collection for Internet of Things: A Survey](https://doi.org/10.1109/jiot.2022.3176903)
46|30|63|缺测重建|[Towards simplicial coverage repair for mobile robot teams](https://doi.org/10.1109/robot.2010.5509808)
47|44|40|缺测重建|[Analysis and Comparison of Clothoid and Dubins Algorithms for UAV Trajectory Generation](https://doi.org/10.33915/etd.7059)
48|34|55|误差控制|[Extended Target Adaptive Beamforming for ISAC: A Perspective of Predictive Error Ellipse](https://doi.org/10.1109/twc.2026.3652714)
49|29|74|回路核验|[Coverage path planning for mobile robot based on genetic algorithm](https://doi.org/10.1109/iweca.2014.6845726)
50|55|35|回路核验|[Sensors for Mobile Robots](https://doi.org/10.1007/978-3-642-41610-1_159-2)
51|38|53|误差控制|[Online Coverage by a Tethered Autonomous Mobile Robot in Planar Unknown Environments](https://doi.org/10.15607/rss.2013.ix.007)
52|46|43|误差控制|[Sensing Data Collection, UAV Trajectory Control, and Resource Allocation in UAV-Enabled Federated Learning Systems](https://doi.org/10.36227/techrxiv.173220828.85143330/v1)
53|42|48|回路核验|[Terrain coverage of an unknown room by an autonomous mobile robot](https://doi.org/10.2172/196477)
54|69|33|补传|[Embedded Firmware Development for Flight Control, Telemetry, and Video Streaming for DIY UAV Research](https://doi.org/10.48550/arxiv.2607.23220)
55|70|36|补传|[5.1 - Academic experiences with an 802.15.4 based telemetry system for UAV applications](https://doi.org/10.5162/etc2014/5.1)
56|59|41|回路核验|[Resource-Performance Tradeoff Analysis for Mobile Robots](https://doi.org/10.1109/lra.2018.2803814)
57|49|49|误差控制|[YOLO-Based Pedestrian Trajectory Analysis for Zebra Crossing Safety and Suitability Evaluation Using UAV Data](https://doi.org/10.70609/g-tech.v10i1.8852)
58|57|44|补传|[A Survey of Channel Modeling for UAV Communications](https://doi.org/10.1109/comst.2018.2856587)
59|74|38|回路核验|[Autonomous Surface Exploration for Mobile Robots](https://openalex.org/W2097189134)
60|66|42|回路核验|[Retractable Wireless Charging Windings for Inspection Robots](https://doi.org/10.3390/app15126530)
61|61|45|补传|[Cognitive Denial of Service (C-DoS): Exploiting Operator Trust via Telemetry Manipulation in UAV Ground Control Stations](https://doi.org/10.2139/ssrn.7114098)
62|78|39|补传|[Asynchronous error event sampling: an adaptive importance sampling technique for fast measurement of low error rates in digital communication systems](https://doi.org/10.1109/milcom.1998.726961)
63|47|61|回路核验|[MULTI-ROBOT COVERAGE WITH DYNAMIC COVERAGE INFORMATION COMPRESSION](https://doi.org/10.5220/0003538202360241)
64|48|60|回路核验|[Embodied AI in Mobile Robot Simulation with EyeSim: Coverage Path Planning with Large Language Models](https://doi.org/10.5220/0013455100003970)
65|43|77|回路核验|[Development of an Impregnation End-Effector with Fiber Tension Monitoring for Robotic Coreless Filament Winding](https://doi.org/10.3390/pr9050806)
66|56|58|补传|[A Survey on Spectrum Management for Unmanned Aerial Vehicles (UAVs)](https://doi.org/10.1109/access.2021.3138048)
67|50|68|误差控制|[Gas source localisation by constructing concentration gridmaps with a mobile robot](https://openalex.org/W1488017639)
68|45|80|缺测重建|[Modernity and Muslims: Toward a Selective Retrieval](https://doi.org/10.35632/ajis.v28i1.345)
69|52|70|回路核验|[Investigation of active tension control in robotic coreless filament winding](https://openalex.org/W7242652176)
70|71|52|补传|[5.4 - Multi-Band (Ku, C, Wideband - Satcom, Narrowband Satcom) Telemetry Test System for UAV Application](https://doi.org/10.5162/etc2016/5.4)
71|76|50|回路核验|[Evaluation of on-line topological coverage path planning for mobile cleaning robots](https://openalex.org/W2786809553)
72|67|59|补传|[A Survey on Machine-Learning Techniques for UAV-Based Communications](https://doi.org/10.3390/s19235170)
73|63|66|误差控制|[Investigation of Wind Effects on UAV Adaptive PID Based MPC Control System](https://doi.org/10.29019/enfoqueute.1032)
74|72|65|补传|[Comparison of MODIS 3 km and 10 km resolution aerosol optical depth retrievals over land with airborne sunphotometer measurements during ARCTAS summer 2008](https://doi.org/10.5194/acp-14-2015-2014)
75|62|76|缺测重建|[Automating CapCom Using Mobile Agents and Robotic Assistants](https://doi.org/10.2514/6.2005-2659)
76|73|71|缺测重建|[Data and code for Selectivity and warning-time costs of missing-input tolerance in two insect-inspired looming detectors](https://doi.org/10.5281/zenodo.24152307)
77|81|69|回路核验|[Simulation Study on the Cutting Trajectory of Ball-End Tools Based on Winding Number](https://doi.org/10.2139/ssrn.4775108)
78|80|73|误差控制|[Retrieval-Augmented Reliability-Aware Selective Inference for Visual Classification](https://doi.org/10.55708/js0509001)
79|75|81|补传|[A spatially variable light-frequency-selective component-based, airborne pushbroom imaging spectrometer for the water environment](https://openalex.org/W216278846)
80|77|79|缺测重建|[Figure 2—source data 1. Copy number estimation used for the geo-climatic associations and GWASs.](https://doi.org/10.7554/elife.15716.010)
81|79|78|缺测重建|[Retrieval-Augmented Generation with Graphs (GraphRAG)](https://doi.org/10.48550/arxiv.2501.00309)