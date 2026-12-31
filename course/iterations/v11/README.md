# V11　近一年无人机视觉语言导航专题综述

检索日为 2026-12-31。按 arXiv 首次提交日期（UTC）筛选，纳入 2026-01-01 至 2026-12-31 的研究，修订日期不重置时间窗口。

## 从 16 条资料到 11 篇论文

[阅读正式综述](../../../相关进展综述.md) · [核读清单](../../annual.json) · [自动测试](tests.txt)

直接检索时使用 UAV vision language navigation、long horizon、memory、backtracking、trajectory evaluation 等词限定日期，逐项核对 arXiv 提交历史。第一批选取 9 篇。在线补检用 [arXiv 检索式和返回片段](20261231T124949Z-0ebf3be7/search.json) 补入候选。两批按 arXiv 编号合并。每轮的 16 条记录高度重合，不累计。

| 轮次与代码 | 实测 | 调整理由 |
|---|---|---|
| [首次检索](20261231T124949Z-0ebf3be7/review.md) 1ecd6df | 在线 8 条与已核 9 条重合 1 条。Qwen 将全部候选标作运动与避障 | 单看大模型标签会遗漏进度与纠错研究 |
| [核对词面依据](20261231T125455Z-512dcf85/review.md) 9764f82 | 9 条分类缺少对应线索。补读并纳入 AirInspect 和 TriNav-UAV，核读集增至 11 篇 | 对照摘要与正文后发现，抵达与完成、同场景配对是此次综述需要的直接证据 |
| [限制主题选择](20261231T125628Z-baad9037/review.md) ae673ea | 10 条只有一个关键词主题，5 条由 Qwen 辅助选择，1 条待核 | 限制模型可选标签，保留不确定性。不能用词面命中表示分类准确率 |

另外 5 条只保留为候选。按题名和可见片段判断，Adaptive Fast-Slow 涉及计算调度，ViewFly 和 AeroDive 更关注视点或规划，IndoorUAV-v2 扩充室内基准，SkyWard 关注局部风险。未将这 5 条当作已完成全文核读的证据。专题选文以整圈任务和进度评价为中心，兼顾动作可行性。

每次运行的 session.json 含版本与时间，source 保留当次代码，input.json 和 tags.json 对应输入与标签。往期文档保存在 [上一版 Git 快照](https://github.com/wangxihao0409-alt/SatNav/tree/a5fc095)，不参与本次合成。
