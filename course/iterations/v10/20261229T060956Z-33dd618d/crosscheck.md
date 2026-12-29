# 反证优先复核

## 先查看已核资料

优先检查 [Baran §3.3](https://erikdemaine.org/theses/ibaran.pdf#page=35)。该文已按可达椭圆决定是否增加采样以确定绕数。不能把这一机制作为首创点。

模型与笔记人工主类不一致的编号为 CN114095130B、CN120913292A、E13、H12。逐条见下表。标为 other 的记录也要保留。

材料 | 模型判断 | 人工主类 | 核对理由
---|---|---|---
[E13](https://doi.org/10.1553/giscience2013s169) 摘要 | adaptive_winding | other | 用误差椭圆控制采样已有先例。
[H12](https://pure.au.dk/portal/en/publications/homotopic-polygonal-line-simplification/) 摘要 | adaptive_winding | other | 已知路径的保形简化与主动读取缺失观测的问题不同。
[CN114095130B](https://patents.google.com/patent/CN114095130B/zh#claims) 权利要求 1 | other | log_retrieval | 无人机丢包按需重传和缓存不可用时停止已公开。
[CN120913292A](https://patents.google.com/patent/CN120913292A/zh#claims) 权利要求 1 | other | log_retrieval | 异常触发调阅历史记录已有先例。这里的判定目标是操作归因。

## 在线候选与已核材料交叉核对

本轮共 68 条，按规范化题名匹配到 2 条已核线索。已核题名置顶，其次按摘要命中词、标题和短片段筛查跨领域机制，其余保留原顺序。置顶使用了已知资料，不能据此评估未知文献召回率。题名相同仍需核查版本。

模型把原始序号 4、7、9 归为自适应绕数，但可见文本没有同时出现绕数与采样依据。暂缓采用这些标签，需读原文。

复核顺序 | 原序号 | 题名 | 已核题名 | 机制线索
---|---|---|---|---
1 | 51 | [Adaptive algorithms for problems involving black-box Lipschitz functions](https://openalex.org/W1587715662) | B04 | 绕数与自适应取样或函数界同现
2 | 58 | [Proving the existence of loops in robot trajectories](https://doi.org/10.1177/0278364918808367) | R18 | 机器人回路存在性
3 | 3 | [Energy-Calibrated Task-Oriented Communication for Cooperative Multi-UAV Edge Inference](https://doi.org/10.1109/lwc.2026.3762316) | — | 回传或日志调取
4 | 4 | [Selective Early Retransmissions Based on Channel Classification for UAV Control Link](https://doi.org/10.1109/pimrc59610.2024.10817360) | — | 回传或日志调取
5 | 5 | [Neural Quadrature Rule and Autoregressive Adaptive Sampling](https://doi.org/10.1145/3811318) | — | 绕数与自适应取样或函数界同现
6 | 9 | [UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480) | — | 回传或日志调取
7 | 20 | [A sharp winding bound for free-centre Föppl–von Kármán cones](https://doi.org/10.5281/zenodo.25672120) | — | 绕数与自适应取样或函数界同现
8 | 21 | [On Numerical Evaluation of the Winding Number of a Plane Vector Field](https://openalex.org/W2272214232) | — | 绕数与自适应取样或函数界同现
9 | 1 | [A Unified Closed-Loop Motion Planning Approach For An I-AUV In Cluttered Environment With Localization Uncertainty](https://doi.org/10.1109/icra.2019.8794300) | — | 原始排序
10 | 2 | [Symmetry-Breaking in Multi-Agent Navigation: Winding Number-Aware MPC with a Learned Topological Strategy](https://doi.org/10.1109/iros61738.2026.11776354) | — | 原始排序
11 | 6 | [Homotopy Route Generation Model for Robust Trajectory Planning](https://doi.org/10.1007/978-4-431-56423-2_4) | — | 原始排序
12 | 7 | [Three-stage homotopy approach for asteroid landing desensitized trajectory optimization initialized via quadratic programming](https://doi.org/10.1016/j.asr.2025.11.117) | — | 原始排序
13 | 8 | [Topological Trajectory Prediction with Homotopy Classes](https://doi.org/10.1109/icra48891.2023.10160250) | — | 原始排序
14 | 10 | [A Second-Order Gradient Solver using a Homotopy Method for Space Trajectory Problems](https://doi.org/10.2514/6.2010-7827) | — | 原始排序
15 | 11 | [Angles, Logarithms, and the Winding Number](https://doi.org/10.1017/9781108505468.010) | — | 原始排序
16 | 12 | [Angles, logarithms, and the winding number](https://doi.org/10.1017/cbo9781139171632.009) | — | 原始排序
17 | 13 | [Strategic 4D Trajectory Deconfliction Considering Trajectory Uncertainty](https://doi.org/10.1061/9780784481523.243) | — | 原始排序
18 | 14 | [Integrals and the winding number](https://doi.org/10.1090/stml/076/05) | — | 原始排序
19 | 15 | [Real-space representation of the winding number for a one-dimensional chiral-symmetric topological insulator](https://doi.org/10.1103/physrevb.103.224208) | — | 原始排序
20 | 16 | [Aircraft trajectory planning under wind uncertainties](https://doi.org/10.1109/dasc.2016.7777955) | — | 原始排序
21 | 17 | [Trajectory-based operations — Robust planning under trajectory uncertainty](https://doi.org/10.1109/dasc.2016.7778019) | — | 原始排序
22 | 18 | [Homotopy-Aware Corridor Generation Without Predefined Reference Paths](https://doi.org/10.1109/lra.2026.3723318) | — | 原始排序
23 | 19 | [Error-Bounded Adaptive Generalized Winding Number Evaluation for B-Reps supp1-3744785.pdf](https://doi.org/10.1109/tvcg.2026.3744785/mm1) | — | 原始排序
24 | 22 | [Finding the number of roots of a polynomial in a plane region using the winding number](https://doi.org/10.1016/j.camwa.2013.11.013) | — | 原始排序
25 | 23 | [Influence of winding speed and winding trajectory on tension in robotized filament winding of full section parts](https://doi.org/10.1016/j.compscitech.2005.01.007) | — | 原始排序
26 | 24 | [Vinnicombe's winding number condition is not transitive: Impacts for adaptive control](https://doi.org/10.1016/s1474-6670%2817%2931565-3) | — | 原始排序
27 | 25 | [The winding number](https://doi.org/10.1090/stml/076/03) | — | 原始排序
28 | 26 | [Winding Number, Density of States, and Acceleration](https://doi.org/10.1093/imrn/rnae018) | — | 原始排序
29 | 27 | [A performance analysis of selective-repeat ARQ with multicopy retransmission](https://doi.org/10.1109/icupc.1995.496944) | — | 原始排序
30 | 28 | [Design Choices for Selective-Repeat Retransmission Protocols](https://doi.org/10.1109/tcom.1981.1095078) | — | 原始排序
31 | 29 | [Homotopy method for optimal control of linear systems with parameter uncertainty](https://doi.org/10.17918/00008173) | — | 原始排序
32 | 30 | [Multi-Functional Autonomous Power Line Retrieval Drone with In-Flight Charging for Enhanced Emergency Response and Smart City Applications](https://doi.org/10.2514/6.2024-85684) | — | 原始排序
33 | 31 | [A Non-Geodesic Trajectory Design Method and Its Post-Processing for Robotic Filament Winding of Composite Tee Pipes](https://doi.org/10.3390/ma14040847) | — | 原始排序
34 | 32 | [Linking number (L; topological winding number, α)](https://doi.org/10.1002/9783527678679.dg06867) | — | 原始排序
35 | 33 | [Trajectory Planning for Winding Process of Small-Sized Motor Stator Winding Robot](https://doi.org/10.1007/978-981-32-9941-2_91) | — | 原始排序
36 | 34 | [Reliable and energy-efficient UAV-assisted air-to-ground transmission: Design, modeling and analysis](https://doi.org/10.1016/j.comcom.2023.03.019) | — | 原始排序
37 | 35 | [A novel federated learning-based IDS for enhancing UAVs privacy and security](https://doi.org/10.1016/j.iot.2025.101592) | — | 原始排序
38 | 36 | [Autonomous drone system with integrated vision-based control for marine buoy retrieval](https://doi.org/10.1051/matecconf/202541710003) | — | 原始排序
39 | 37 | [Motion and Trajectory Planning and Simulation of a High Frequency Transformer Winding Robot Pose](https://doi.org/10.1088/1742-6596/2501/1/012044) | — | 原始排序
40 | 38 | [Drone Flight Log Forensics with BERT-based Entity Recognition](https://doi.org/10.1109/asiancomnet68615.2025.11579570) | — | 原始排序
41 | 39 | [A Survey of Channel Modeling for UAV Communications](https://doi.org/10.1109/comst.2018.2856587) | — | 原始排序
42 | 40 | [Analysis of Selective Retransmission Techniques for Differentially Encoded Data](https://doi.org/10.1109/icc.2009.5198746) | — | 原始排序
43 | 41 | [NURBS based trajectory generation for an industrial five axis needle winding robot](https://doi.org/10.1109/iccar.2018.8384640) | — | 原始排序
44 | 42 | [Consideration of SCTP selective retransmission under the endpoints time non-synchronization](https://doi.org/10.1109/isac.2010.5671370) | — | 原始排序
45 | 43 | [TFRC and RTT thresholds interdependence in a selective retransmission scheme](https://doi.org/10.1109/iscc.2009.5202239) | — | 原始排序
46 | 44 | [Need for Adaptive Sampling](https://doi.org/10.1201/b15675-5) | — | 原始排序
47 | 45 | [A Confidence-Aware Multi-Layer Framework for Drone Forensic Inference Using Heterogeneous Digital Evidence Sources and Flight Logs Analysis](https://doi.org/10.14569/ijacsa.2026.0170202) | — | 原始排序
48 | 46 | [A Metamorphic Artificial Age Score (AAS) Decision-Support Prototype for Flight-Log-Based Drone Propeller Health Monitoring](https://doi.org/10.21203/rs.3.rs-9907110/v1) | — | 原始排序
49 | 47 | [Beyond Flight: Enhancing the Internet of Drones with Blockchain Technologies](https://doi.org/10.3390/drones8060219) | — | 原始排序
50 | 48 | [Drone Forensics: Investigating the Challenges and Solutions in the Age of UAVs](https://doi.org/10.46254/in04.20240186) | — | 原始排序
51 | 49 | [  Winding number forces universal synchronisation  ](https://doi.org/10.48550/arxiv.2610.15686) | — | 原始排序
52 | 50 | [Figure 2: Drone flight protocols for the three drone approach tests.](https://doi.org/10.7717/peerj.8129/fig-2) | — | 原始排序
53 | 52 | [DFLER: Drone Flight Log Entity Recognizer to support forensic investigation on drone device](https://doi.org/10.1016/j.simpa.2022.100457) | — | 原始排序
54 | 53 | [A Survey on Spectrum Management for Unmanned Aerial Vehicles (UAVs)](https://doi.org/10.1109/access.2021.3138048) | — | 原始排序
55 | 54 | [Drone Flight Log Anomaly Severity Classification via Sentence Embedding](https://doi.org/10.1109/icoabcd59879.2023.10390959) | — | 原始排序
56 | 55 | [Uncertainty-Aware Trajectory Planning: Using Uncertainty Quantification and Propagation in Traversability Prediction of Planetary Rovers supp1-3341289.pdf](https://doi.org/10.1109/mra.2023.3341289/mm1) | — | 原始排序
57 | 56 | [Winding Time Reduction in Robotized Filament Winding: Winding Trajectory Planning by Die Boundary Offsetting](https://doi.org/10.1115/detc2005-85540) | — | 原始排序
58 | 57 | [Research on trajectory planning of robot automatic winding](https://doi.org/10.1117/12.2687089) | — | 原始排序
59 | 59 | [Monitoring Selective Logging in a Pine-Dominated Forest in Central Germany with Repeated Drone Flights Utilizing A Low Cost RTK Quadcopter](https://doi.org/10.3390/drones4020011) | — | 原始排序
60 | 60 | [Fabrication of High-Quality Polymer Composite Frame by a New Method of Fiber Winding Process](https://doi.org/10.3390/polym12051037) | — | 原始排序
61 | 61 | [Trajectory optimization under uncertainty for autonomous vehicles](https://doi.org/10.70675/2a7d2c9fz08c8z439fza245zb84ef5c3c479) | — | 原始排序
62 | 62 | [An adaptive sampling technique to correct large passivity violations](https://openalex.org/W2142120557) | — | 原始排序
63 | 63 | [Severity-Oriented Multiclass Drone Flight Logs Anomaly Detection](https://doi.org/10.1109/access.2024.3396926) | — | 原始排序
64 | 64 | [Adaptive winding pin and hooking capacity model for coreless filament winding](https://doi.org/10.1177/07316844221094777) | — | 原始排序
65 | 65 | [Optimal design of winding transposition of power transformer using adaptive co-kriging surrogate model](https://doi.org/10.1109/cefc.2016.7816137) | — | 原始排序
66 | 66 | [Optimal Design of Winding Transposition of Power Transformer Using Adaptive Co-Kriging Surrogate Model](https://doi.org/10.1109/tmag.2017.2659705) | — | 原始排序
67 | 67 | [The winding number in functional analysis](https://doi.org/10.1090/stml/076/07) | — | 原始排序
68 | 68 | [Simulation Study on the Cutting Trajectory of Ball-End Tools Based on Winding Number](https://doi.org/10.2139/ssrn.4775108) | — | 原始排序
