# SatNav 近一年论文筛选与综述

[阅读正式综述](../相关进展综述.md) · [查看 V11 检索过程](iterations/v11/) · [阅读课程报告](../report.md)

## 运行

在仓库根目录使用 Python 3.10+ 与 requests。Windows x64 可双击 Search-SatNav.cmd 选 1 联网检索、3 离线筛选、7 本地 Qwen 辅助联网筛选、8 本地 Qwen 辅助离线筛选。其余历史选项用于旧实验，不参与近一年综述。

```powershell
python -m pip install requests
python -X utf8 course/agent.py
python -X utf8 course/agent.py --online --goal "progress stopping memory" --limit 20
python -X utf8 course/agent.py --llm --download-llm --search-live
python -X utf8 course/agent.py --llm
```

按运行日 UTC 向前取十二个月，排除上年同日，包含当天。联网使用 arXiv 的 submittedDate，返回后核对 published，不使用 updated。缺少首次提交日期的资料不进入模型。按 arXiv 编号合并不同版本。联网接口最多取 30 条，默认 8 条，使用英文关键词。网络失败时明确记录，仍可浏览核读材料。关键词只限定新增在线候选。

本地 Qwen 的运行环境和模型首次下载约 1.2 GB，存入 output/llm，校验文件摘要后以 CPU 推理。系统把同一条资料可能涉及的多个主题交给 Qwen 选择。只有一个匹配主题时由规则归类，没有线索时待核。每次在 course/iterations/runs 下创建独立目录，保留输入、搜索状态、提示、响应和主题清单。未调用模型的条目没有对应提示文件。

## 文献综述与版本管理

本次交付的综述是固定的 2026 年快照。先阅读候选论文，再更新 [核读资料](annual.json) 和 [综述正文](annual_review.md)。仅当研究时段变化时调整 annual.py 的 CUTOFF、正文日期和测试。不要直接将候选自动当作正式参考文献。

```powershell
python -X utf8 course/agent.py --survey
python -X utf8 course/agent.py --sync-docs
git diff --stat
```

第一条重建综述及按时间排序的参考文献。第二条同时以 report.md 更新 README.md。先在报告中修改正文。历史版本的入口说明保留在 [V10 快照](https://github.com/wangxihao0409-alt/SatNav/blob/a5fc095/course/AGENT.md)。
