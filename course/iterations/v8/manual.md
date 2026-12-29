# 核读记录与实验设计

先用公开网页核读下列材料，再把英文转述作为模型检查集。模型重新检索到相同标题时，仅计为找回资料。独立的网页检索不计入 OpenAlex 或 Crossref 的请求次数。

| 查询词（选摘） | 原始资料和位置 | 对本方案的影响 |
|---|---|---|
| winding number Lipschitz curve oracle adaptive sample points | [Baran，MIT 硕士论文 §3.3，页 35–38](https://erikdemaine.org/theses/ibaran.pdf#page=35) · [馆藏](https://dspace.mit.edu/entities/publication/8a8697a2-6ff5-4c97-9a77-00d1ccd83266) | 命题 13 与图 3-3 给出可达椭圆判别、增加采样、用多边形计算绕数。撤回这一机制的首创主张。 |
| winding numbers multiple obstacles motion planning vector | [Wang 与 Bhattacharya 图 5](https://www.lehigh.edu/~sub216/local-files/workspace_planning_v2_9d525.pdf#page=3) | 利用相对多个障碍的绕数向量区分路径。 |
| 轨迹 补传 遥测 数据包 重传 历史 | [CN114095130B 权项 1](https://patents.google.com/patent/CN114095130B/zh#claims) · [CN120913292A 权项 1](https://patents.google.com/patent/CN120913292A/zh#claims) | 分别涉及缺包补传、异常触发历史数据调阅。还需核对触发是否由绕行判定驱动。 |

## 可复现对照

[图 3-3 第 7 步](https://erikdemaine.org/theses/ibaran.pdf#page=37)在精确观测、单原点、归一化参数下利用两端距离决定采样位置。换算为秒后取 `t = (ta + tb + (da - db)/v)/2`。仅在两端等距时与时间中点相同。见 [pick 与 simulate](../../prior_compare.py)。距离平衡版按椭圆余量最大的参考点计算，四舍六入、恰逢半整数取偶，限制在开区间内。联合版分别对左右端取各活跃参考点中最小距离。两者都只是离散启发式，不能沿用原定理 6 的性能保证。

共同条件为速度上界 12 m/s，定位误差上界 1 m，机载记录 1 Hz，参考点为 (−14,0) 和 (14,0)。合成观测未另加定位噪声。选择时间跨度最长的待核段，仅补读未取得的内部时间戳。每例删除 13 个点。原组删除 4–16 秒。扩展组分别删除 1–13、18–30 或 2–8 与 21–27 秒。半径逐米取 35–55 米。共 147 种输入，每种运行三种方法，合计 441 次。

运行 `python -m course.prior_compare output/new-comparison`，每次指定新目录。[汇总](control/summary.csv) · [逐次读取时间戳](control/traces.csv)。未测真实链路时延、字节数、实飞和绕行区域覆盖。
