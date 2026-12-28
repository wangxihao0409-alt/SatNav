# SatNav 检索 Agent 迭代档案

[使用方法](../AGENT.md) · [最新联网检索](v4/20261228T092950Z-3675f3af/review.md) · [课程报告](../../report.md)

|版本与代码|保留的过程文件|为什么修改|
|---|---|---|
|[V1](v1/) · [09d21e6](https://github.com/wangxihao0409-alt/SatNav/commit/09d21e6)|[联网](v1/online/review.md)、[离线](v1/offline/review.md)、初版代码、重试标题|首次记录 47 条，固定输出路径会覆盖旧结果。只归档已有文件。|
|[V2](v2/) · [2df6652](https://github.com/wangxihao0409-alt/SatNav/commit/2df6652)|[运行 A](v2/20261228T092258Z-70b4db7d/)、[运行 B](v2/20261228T092259Z-467f79aa/)|相同命令连续执行两次，验证分目录、分轮记录和源码快照。|
|[V3](v3/20261228T092646Z-23597451/) · [4536617](https://github.com/wangxihao0409-alt/SatNav/commit/4536617)|[双源查询](v3/20261228T092646Z-23597451/review.md)、[补查计划](v3/20261228T092646Z-23597451/plan-2.json)|12 组成功 10 组，在线记录 75 条。误收刀具绕数、漏标缺测与重传。|
|[V4 离线对照](v4/20261228T092939Z-d73a5d02/) · [9ca71a2](https://github.com/wangxihao0409-alt/SatNav/commit/9ca71a2)|[同批复核](v4/20261228T092939Z-d73a5d02/review.md)、[6 条差异](v4/20261228T092939Z-d73a5d02/diff.json)|保持原 75 条在线记录不变，补充术语并调低跨领域误命中权重。|
|[V4 联网验证](v4/20261228T092950Z-3675f3af/) · 9ca71a2|[检索结果](v4/20261228T092950Z-3675f3af/review.md)、[失败请求](v4/20261228T092950Z-3675f3af/round-2-query-4.json)、[算法对照](v4/control.csv)|检索词改变后得到 81 条在线记录，定位到同时命中误差椭圆与自适应采样的论文。两个版本的条数不能相加或直接用来比较准确率。|

V2 起每个目录都有 session.json 与 source。V3 起按检索计划、各来源返回的题名和命中词、分轮决策、汇总、报告分别保存。离线复核使用 input.json 和 diff.json。没有复制整篇论文或保存登录凭据。新运行写入 runs 的独立子目录，不会自动向 GitHub 发布。
