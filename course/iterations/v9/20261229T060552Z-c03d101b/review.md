# 本地大模型反证检索

Qwen2.5-1.5B-Instruct-Q4_K_M，固定随机种子 42。每次返回的提示、输出和用量均保存在同一目录。

## 模型从候选词表中选择的检索词

主题 | 首轮 | 反馈后
---|---|---
geometry|winding number Lipschitz|winding number adaptive sampling
telemetry|UAV selective retransmission|drone flight log retrieval
combined|winding number robot trajectory|homotopy trajectory uncertainty

在线请求成功 12/12 组，去重在线记录 68 条。

## 已核资料的模型分类

以下资料来自另行核读的来源。模型只看英文摘要笔记，用句号编号选择笔记原句。笔记是转述。模型结论需人工判读。

证据 | 首要类别 | 命中笔记短语 | 原文核读
---|---|---|---
[B04](https://erikdemaine.org/theses/ibaran.pdf#page=35) §3.3，命题 13、图 3-3、定理 6|adaptive_winding|Once all intervals are resolved the polygon gives the winding number.|有界速度曲线、椭圆判别、选择性补采和绕数停止条件均已有先例。原文按端点距离取样，不是固定时间中点。
[W18](https://www.lehigh.edu/~sub216/local-files/workspace_planning_v2_9d525.pdf#page=3) 图 5，路径标记|multiple_targets|Trajectories in a robot workspace use a vector of winding numbers around two obstacles to distinguish paths.|多目标绕数向量已用于路径区分，不能只靠增加参考点主张首创。
[R18](https://arxiv.org/abs/1712.01341) 摘要|other|Topological degree establishes loop existence for robot trajectories under bounded errors using proprioceptive data.|已能验证误差范围内存在回路。需区分是否按要求环绕特定对象。
[E13](https://doi.org/10.1553/giscience2013s169) 摘要|adaptive_winding|The trajectory sampling rate is adapted using error ellipses and an uncertainty threshold.|用误差椭圆控制采样已有先例。
[H12](https://pure.au.dk/portal/en/publications/homotopic-polygonal-line-simplification/) 摘要|adaptive_winding|The objective is to reduce the number of path points while preserving homotopy relative to point obstacles.|已知路径的保形简化与主动读取缺失观测的问题不同。
[CN114095130B](https://patents.google.com/patent/CN114095130B/zh#claims) 权利要求 1|other|Ground station requests retransmission of missing UAV data packets and stops requesting when the buffer cannot supply them.|无人机丢包按需重传和缓存不可用时停止已公开。
[CN112180955B](https://patents.google.com/patent/CN112180955B/zh#claims) 权利要求 1|other|Unresolved inspection points trigger a new inspection request and replanned flight to take another image.|证据不足触发重新检查已有先例，复飞拍照与读取机载记录仍有区别。
[CN113112640A](https://patents.google.com/patent/CN113112640A/zh#claims) 权利要求 1|other|On startup, flight logs are passed to the onboard system and uploaded to a server through a streaming channel.|机载飞行日志流式上传属于已有方案。
[CN120913292A](https://patents.google.com/patent/CN120913292A/zh#claims) 权利要求 1|other|Flight anomalies trigger retrieval of historical and real-time data for attribution of pilot error.|异常触发调阅历史记录已有先例。这里的判定目标是操作归因。
[CN111781954A](https://patents.google.com/patent/CN111781954A/zh#claims) 权利要求 1|other|Inspection routes are split into ordered subtasks according to waypoint counts and uploaded for execution.|按航点数量分割任务涉及执行前调度，不能直接当作缺测核验。

## 分项反证（人工核读，独立于模型）

✓ 表示所列章节或权项有相应内容，空格表示在核读范围内未确认。各行独立看待，不能把多项来源合并成单篇披露。

材料 | 可达椭圆筛段 | 按需取样求绕数 | 多目标绕数 | 按需调历史或缺包数据 | 绕数触发机载补读 | 模型与人工主类一致
---|---|---|---|---|---|---
[B04](https://erikdemaine.org/theses/ibaran.pdf#page=35) §3.3，命题 13、图 3-3、定理 6 | ✓ | ✓ |   |   |   | 是
[W18](https://www.lehigh.edu/~sub216/local-files/workspace_planning_v2_9d525.pdf#page=3) 图 5，路径标记 |   |   | ✓ |   |   | 是
[R18](https://arxiv.org/abs/1712.01341) 摘要 |   |   |   |   |   | 是
[E13](https://doi.org/10.1553/giscience2013s169) 摘要 |   |   |   |   |   | 待核
[H12](https://pure.au.dk/portal/en/publications/homotopic-polygonal-line-simplification/) 摘要 |   |   |   |   |   | 待核
[CN114095130B](https://patents.google.com/patent/CN114095130B/zh#claims) 权利要求 1 |   |   |   | ✓ |   | 待核
[CN112180955B](https://patents.google.com/patent/CN112180955B/zh#claims) 权利要求 1 |   |   |   |   |   | 是
[CN113112640A](https://patents.google.com/patent/CN113112640A/zh#claims) 权利要求 1 |   |   |   |   |   | 是
[CN120913292A](https://patents.google.com/patent/CN120913292A/zh#claims) 权利要求 1 |   |   |   | ✓ |   | 待核
[CN111781954A](https://patents.google.com/patent/CN111781954A/zh#claims) 权利要求 1 |   |   |   |   |   | 是

固定笔记集主类一致 6/10。这是开发集自检，不能外推检索召回率。
B04 足以推翻宽泛的核心算法首创说法。最后一列技术特征仍需单独检索和验证，不能由空格推断新颖性。

## 在线前十初筛

使用标题和可用的短摘要片段。下表只是模型猜测，需打开原文核实。

序号 | 来源 | 模型主类 | 选中的依据
---|---|---|---
1 | [A Unified Closed-Loop Motion Planning Approach For An I-AUV In Cluttered Environment With Localization Uncertainty](https://doi.org/10.1109/icra.2019.8794300) | other | in a cluttered environment with localization uncertainty.
2 | [Symmetry-Breaking in Multi-Agent Navigation: Winding Number-Aware MPC with a Learned Topological Strategy](https://doi.org/10.1109/iros61738.2026.11776354) | other | The learning-based Planner
3 | [Energy-Calibrated Task-Oriented Communication for Cooperative Multi-UAV Edge Inference](https://doi.org/10.1109/lwc.2026.3762316) | other | observations.
4 | [Selective Early Retransmissions Based on Channel Classification for UAV Control Link](https://doi.org/10.1109/pimrc59610.2024.10817360) | adaptive_winding | Selective Early Retransmissions Based on Channel Classification for UAV Control Link.
5 | [Neural Quadrature Rule and Autoregressive Adaptive Sampling](https://doi.org/10.1145/3811318) | adaptive_winding | Neural Quadrature Rule and Autoregressive Adaptive Sampling.
6 | [Homotopy Route Generation Model for Robust Trajectory Planning](https://doi.org/10.1007/978-4-431-56423-2_4) | other | Homotopy Route Generation Model for Robust Trajectory Planning
7 | [Three-stage homotopy approach for asteroid landing desensitized trajectory optimization initialized via quadratic programming](https://doi.org/10.1016/j.asr.2025.11.117) | adaptive_winding | Three-stage homotopy approach for asteroid landing desensitized trajectory optimization initialized via quadratic programming
8 | [Topological Trajectory Prediction with Homotopy Classes](https://doi.org/10.1109/icra48891.2023.10160250) | other | of trajectories under consideration, we utilise homotopy classes to partition the space into countably many mathematically equivalent classes.
9 | [UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480) | adaptive_winding | UAV trajectory design based on retransmission
10 | [A Second-Order Gradient Solver using a Homotopy Method for Space Trajectory Problems](https://doi.org/10.2514/6.2010-7827) | other | A Second-Order Gradient Solver using a Homotopy Method for Space Trajectory Problems

## 在线候选（未逐篇核验）

- [A Unified Closed-Loop Motion Planning Approach For An I-AUV In Cluttered Environment With Localization Uncertainty](https://doi.org/10.1109/icra.2019.8794300)
- [Symmetry-Breaking in Multi-Agent Navigation: Winding Number-Aware MPC with a Learned Topological Strategy](https://doi.org/10.1109/iros61738.2026.11776354)
- [Energy-Calibrated Task-Oriented Communication for Cooperative Multi-UAV Edge Inference](https://doi.org/10.1109/lwc.2026.3762316)
- [Selective Early Retransmissions Based on Channel Classification for UAV Control Link](https://doi.org/10.1109/pimrc59610.2024.10817360)
- [Neural Quadrature Rule and Autoregressive Adaptive Sampling](https://doi.org/10.1145/3811318)
- [Homotopy Route Generation Model for Robust Trajectory Planning](https://doi.org/10.1007/978-4-431-56423-2_4)
- [Three-stage homotopy approach for asteroid landing desensitized trajectory optimization initialized via quadratic programming](https://doi.org/10.1016/j.asr.2025.11.117)
- [Topological Trajectory Prediction with Homotopy Classes](https://doi.org/10.1109/icra48891.2023.10160250)
- [UAV trajectory design based on retransmission](https://doi.org/10.1117/12.2685480)
- [A Second-Order Gradient Solver using a Homotopy Method for Space Trajectory Problems](https://doi.org/10.2514/6.2010-7827)
- [Angles, Logarithms, and the Winding Number](https://doi.org/10.1017/9781108505468.010)
- [Angles, logarithms, and the winding number](https://doi.org/10.1017/cbo9781139171632.009)
- [Strategic 4D Trajectory Deconfliction Considering Trajectory Uncertainty](https://doi.org/10.1061/9780784481523.243)
- [Integrals and the winding number](https://doi.org/10.1090/stml/076/05)
- [Real-space representation of the winding number for a one-dimensional chiral-symmetric topological insulator](https://doi.org/10.1103/physrevb.103.224208)
- [Aircraft trajectory planning under wind uncertainties](https://doi.org/10.1109/dasc.2016.7777955)
- [Trajectory-based operations — Robust planning under trajectory uncertainty](https://doi.org/10.1109/dasc.2016.7778019)
- [Homotopy-Aware Corridor Generation Without Predefined Reference Paths](https://doi.org/10.1109/lra.2026.3723318)
- [Error-Bounded Adaptive Generalized Winding Number Evaluation for B-Reps supp1-3744785.pdf](https://doi.org/10.1109/tvcg.2026.3744785/mm1)
- [A sharp winding bound for free-centre Föppl–von Kármán cones](https://doi.org/10.5281/zenodo.25672120)
- [On Numerical Evaluation of the Winding Number of a Plane Vector Field](https://openalex.org/W2272214232)
- [Finding the number of roots of a polynomial in a plane region using the winding number](https://doi.org/10.1016/j.camwa.2013.11.013)
- [Influence of winding speed and winding trajectory on tension in robotized filament winding of full section parts](https://doi.org/10.1016/j.compscitech.2005.01.007)
- [Vinnicombe's winding number condition is not transitive: Impacts for adaptive control](https://doi.org/10.1016/s1474-6670%2817%2931565-3)
- [The winding number](https://doi.org/10.1090/stml/076/03)
- [Winding Number, Density of States, and Acceleration](https://doi.org/10.1093/imrn/rnae018)
- [A performance analysis of selective-repeat ARQ with multicopy retransmission](https://doi.org/10.1109/icupc.1995.496944)
- [Design Choices for Selective-Repeat Retransmission Protocols](https://doi.org/10.1109/tcom.1981.1095078)
- [Homotopy method for optimal control of linear systems with parameter uncertainty](https://doi.org/10.17918/00008173)
- [Multi-Functional Autonomous Power Line Retrieval Drone with In-Flight Charging for Enhanced Emergency Response and Smart City Applications](https://doi.org/10.2514/6.2024-85684)
- [A Non-Geodesic Trajectory Design Method and Its Post-Processing for Robotic Filament Winding of Composite Tee Pipes](https://doi.org/10.3390/ma14040847)
- [Linking number (L; topological winding number, α)](https://doi.org/10.1002/9783527678679.dg06867)
- [Trajectory Planning for Winding Process of Small-Sized Motor Stator Winding Robot](https://doi.org/10.1007/978-981-32-9941-2_91)
- [Reliable and energy-efficient UAV-assisted air-to-ground transmission: Design, modeling and analysis](https://doi.org/10.1016/j.comcom.2023.03.019)
- [A novel federated learning-based IDS for enhancing UAVs privacy and security](https://doi.org/10.1016/j.iot.2025.101592)
- [Autonomous drone system with integrated vision-based control for marine buoy retrieval](https://doi.org/10.1051/matecconf/202541710003)
- [Motion and Trajectory Planning and Simulation of a High Frequency Transformer Winding Robot Pose](https://doi.org/10.1088/1742-6596/2501/1/012044)
- [Drone Flight Log Forensics with BERT-based Entity Recognition](https://doi.org/10.1109/asiancomnet68615.2025.11579570)
- [A Survey of Channel Modeling for UAV Communications](https://doi.org/10.1109/comst.2018.2856587)
- [Analysis of Selective Retransmission Techniques for Differentially Encoded Data](https://doi.org/10.1109/icc.2009.5198746)
- [NURBS based trajectory generation for an industrial five axis needle winding robot](https://doi.org/10.1109/iccar.2018.8384640)
- [Consideration of SCTP selective retransmission under the endpoints time non-synchronization](https://doi.org/10.1109/isac.2010.5671370)
- [TFRC and RTT thresholds interdependence in a selective retransmission scheme](https://doi.org/10.1109/iscc.2009.5202239)
- [Need for Adaptive Sampling](https://doi.org/10.1201/b15675-5)
- [A Confidence-Aware Multi-Layer Framework for Drone Forensic Inference Using Heterogeneous Digital Evidence Sources and Flight Logs Analysis](https://doi.org/10.14569/ijacsa.2026.0170202)
- [A Metamorphic Artificial Age Score (AAS) Decision-Support Prototype for Flight-Log-Based Drone Propeller Health Monitoring](https://doi.org/10.21203/rs.3.rs-9907110/v1)
- [Beyond Flight: Enhancing the Internet of Drones with Blockchain Technologies](https://doi.org/10.3390/drones8060219)
- [Drone Forensics: Investigating the Challenges and Solutions in the Age of UAVs](https://doi.org/10.46254/in04.20240186)
- [  Winding number forces universal synchronisation  ](https://doi.org/10.48550/arxiv.2610.15686)
- [Figure 2: Drone flight protocols for the three drone approach tests.](https://doi.org/10.7717/peerj.8129/fig-2)
- [Adaptive algorithms for problems involving black-box Lipschitz functions](https://openalex.org/W1587715662)
- [DFLER: Drone Flight Log Entity Recognizer to support forensic investigation on drone device](https://doi.org/10.1016/j.simpa.2022.100457)
- [A Survey on Spectrum Management for Unmanned Aerial Vehicles (UAVs)](https://doi.org/10.1109/access.2021.3138048)
- [Drone Flight Log Anomaly Severity Classification via Sentence Embedding](https://doi.org/10.1109/icoabcd59879.2023.10390959)
- [Uncertainty-Aware Trajectory Planning: Using Uncertainty Quantification and Propagation in Traversability Prediction of Planetary Rovers supp1-3341289.pdf](https://doi.org/10.1109/mra.2023.3341289/mm1)
- [Winding Time Reduction in Robotized Filament Winding: Winding Trajectory Planning by Die Boundary Offsetting](https://doi.org/10.1115/detc2005-85540)
- [Research on trajectory planning of robot automatic winding](https://doi.org/10.1117/12.2687089)
- [Proving the existence of loops in robot trajectories](https://doi.org/10.1177/0278364918808367)
- [Monitoring Selective Logging in a Pine-Dominated Forest in Central Germany with Repeated Drone Flights Utilizing A Low Cost RTK Quadcopter](https://doi.org/10.3390/drones4020011)
- [Fabrication of High-Quality Polymer Composite Frame by a New Method of Fiber Winding Process](https://doi.org/10.3390/polym12051037)
- [Trajectory optimization under uncertainty for autonomous vehicles](https://doi.org/10.70675/2a7d2c9fz08c8z439fza245zb84ef5c3c479)
- [An adaptive sampling technique to correct large passivity violations](https://openalex.org/W2142120557)
- [Severity-Oriented Multiclass Drone Flight Logs Anomaly Detection](https://doi.org/10.1109/access.2024.3396926)
- [Adaptive winding pin and hooking capacity model for coreless filament winding](https://doi.org/10.1177/07316844221094777)
- [Optimal design of winding transposition of power transformer using adaptive co-kriging surrogate model](https://doi.org/10.1109/cefc.2016.7816137)
- [Optimal Design of Winding Transposition of Power Transformer Using Adaptive Co-Kriging Surrogate Model](https://doi.org/10.1109/tmag.2017.2659705)
- [The winding number in functional analysis](https://doi.org/10.1090/stml/076/07)
- [Simulation Study on the Cutting Trajectory of Ball-End Tools Based on Winding Number](https://doi.org/10.2139/ssrn.4775108)
