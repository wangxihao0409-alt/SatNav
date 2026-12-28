# 专利检索与权项线索

按公开号去重后共 9 件，其中在线发现 4 件（可与种子重合）。2 件取得权项内容，合计 15 项。复用此前结果 2 件。未合并专利同族。

## 查询记录

- [Q1](query-1.json) ("unmanned aerial vehicle") ("flight data") ("retransmission")，2
- [Q2](query-2.json) ("trajectory") ("winding number") ("robot")，503
- [Q3](query-3.json) ("trajectory") ("error ellipse") ("adaptive sampling")，0
- [Q4](query-4.json) 无人机 航迹 数据 补传，2

## 逐项定位

每行按同一权项内的特征数排序。不同权项不拼接，未展开从属引用。仅筛选命中词，不能据此认定完整披露或法律状态。失败项必须另查。

公开号 | 来源 | 公开日 | 解析项数 | 最多命中特征的同一权项
---|---|---|---:|---
[CN112180955B](https://patents.google.com/patent/CN112180955B/zh#claims) 自动巡检无人机的基于视觉反馈的二次复查方法和系统 |  种子 复用 | 待查 | [7](CN112180955B.json) | 第 1 项，补查=复查
[US6868314B1](https://patents.google.com/patent/US6868314B1/en#claims) Unmanned aerial vehicle apparatus, system and method for retrieving data | Q1 | 2005-03-15 | [0](US6868314B1.json) | 解析失败 503
[CN120161761B](https://patents.google.com/patent/CN120161761B/zh#claims) UAV cluster collaborative flight control system and method | Q1 复用 | 2025-10-21 | [8](CN120161761B.json) | 未命中设定术语，需核查同义词
[CN108229719B](https://patents.google.com/patent/CN108229719B/zh#claims) 无人机编队任务分配与航迹规划的多目标优化方法及装置 | Q4 | 2021-12-14 | [0](CN108229719B.json) | 解析失败 503
[CN106774427B](https://patents.google.com/patent/CN106774427B/zh#claims) 基于无人机的水域自动巡检系统及方法 | Q4 | 2020-07-14 | [0](CN106774427B.json) | 解析失败 503
[CN114095130B](https://patents.google.com/patent/CN114095130B/zh#claims) 无人机、地面站及数据传输 |  种子 | 待查 | [0](CN114095130B.json) | 解析失败 503
[CN112823323A](https://patents.google.com/patent/CN112823323A/zh#claims) 巡检方法、无人机、地面控制平台、系统及存储介质 |  种子 | 待查 | [0](CN112823323A.json) | 解析失败 503
[US11532125B2](https://patents.google.com/patent/US11532125B2/en#claims) Three-dimensional model-based coverage path planning method for unmanned aerial vehicles |  种子 | 待查 | [0](US11532125B2.json) | 解析失败 503
[US20200236174A1](https://patents.google.com/patent/US20200236174A1/en#claims) Managing unmanned aerial vehicle flight data |  种子 | 待查 | [0](US20200236174A1.json) | 解析失败 503

核查顺序为原权项、所引用权项、说明书与同族。重点检查何种不确定性会触发哪一次日志请求，以及停止条件。未命中、缺少权项和检索失败均不证明新颖性。