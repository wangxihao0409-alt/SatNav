# 本地大模型反证检索

[先看关键反证与模型误判](crosscheck.md)

Qwen2.5-1.5B-Instruct-Q4_K_M，固定随机种子 42。每次返回的提示、输出和用量均保存在同一目录。

## 模型从候选词表中选择的检索词

主题 | 首轮 | 反馈后
---|---|---
geometry|winding number Lipschitz|winding number adaptive sampling
telemetry|UAV selective retransmission|drone flight log retrieval
combined|winding number robot trajectory|homotopy trajectory uncertainty

本轮仅运行本地模型，没有执行网络检索。

## 已核资料的模型分类

以下资料来自另行核读的来源。模型只看英文摘要笔记，按句子编号选择笔记原句。笔记是转述。模型结论需人工判读。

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

