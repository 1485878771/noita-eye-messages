# Noita 眼睛谜题社区查重清单

**核对日为 2026 年 12 月 14 日。** 本次查看公开项目的默认分支、历史进展文档、公开讨论和已有实验记录。未进入 Noita Discord 受限频道。文中“待核对”只说明所列公开来源没有确认执行，不能保证无人私下做过。

## 最值得先处理的三件事

1. 将位置重合率和方向画线归入已有工作。对照旧实验时注明最早能核实的来源。
2. 若要协助 Lumencrypt，先整理已经做过的相邻求和对照。两种统计问题必须分开。若要继续研究谜底，优先区分短语重置和小幅洗牌。
3. 若准备投入大量算力，先比对算法版本、生成方式、初始牌序、是否处理标头、搜索区间和评分规则。准备执行的区间不算已覆盖。

## 已经有结果，避免直接重跑

| 方向 | 查到的证据 | 下次如何处理 |
|---|---|---|
| 九个首符号 | [Brower 的开头匹配与限制](https://github.com/camelCase12/noita-brief/blob/185c84ae6d51f8bb8c3adc13ce443deba45f878a/OPENING_MATCH.md#L101-L122)。Park–Miller 状态 234899046 在特定逆序洗牌、四舍五入、无预热规则下匹配 9 个首符号。作者承认尝试过多种规则。 | 已独立复核这一特定规则。没有依据把状态当作游戏种子。西二局部链为事后观察，不能拿选过的位置验证自身。 |
| 用同一排列读正文 | [已发的 #433](https://github.com/unsolved-puzzles/unsolved-puzzles/discussions/433)。8 个换顶方案用了 82 个槽位，166 个固定插回方案最少用了 82 个。核对时 0 条评论。 | 排除这两组动作配小型固定槽位字母表。其他基准排列、更新规则、同字多槽、只生成标头仍然开放。 |
| 同位置重合率 | [CodeWarrior0 的结果存档](https://github.com/lamia-zamia/Noita_eyes/blob/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/docs/Noita%20Eye%20Glyphs_%20Analytical%20Overview.md#L296-L317) 与 [原始代码](https://github.com/codewarrior0/noita-eye-glyph-analyses/blob/master/superimp_positional.py)。[Lumencrypt §36](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/RESEARCH.md#L1219-L1244) 也已复核。 | 第四轮 31/2,087 是复核。不同语料的随机抽样可作为补充。 |
| 方向指令 | [Toboter 进展文档的存档](https://github.com/lamia-zamia/Noita_eyes/blob/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/docs/Noita%20Eye%20Glyphs%20_Progress_.md#L166-L176) 记录了按行、列、三联符方向画线及相对转向。[议题 #169](https://github.com/unsolved-puzzles/unsolved-puzzles/issues/169) 提出按方向读圆盘。 | 放低画路径的优先级。正视眼触发读取的固定方格表与直接画线有区别，未找到全覆盖证明。圆盘提案没有证实明文。 |
| 猜测原文 | [Kyle Grover 的检查器](https://eyeyeye.ufffd.com/check.html) 验证公共开头、重复与字母分组。[西一新增限制](https://github.com/kylegrover/eyeyeye/blob/40b0ccd994fdadfa561406807042b1b686d40eb1/plaintext.html#L67-L94) 依赖共同牌序、特定重复段与密钥总能阻止相邻重复等条件。 | 有候选句先复用现成检查器，记录约定。通过检查仅说明尚未发生该类矛盾。 |
| 伪随机密钥 | [Grover 的覆盖记录](https://github.com/kylegrover/eyeyeye/blob/40b0ccd994fdadfa561406807042b1b686d40eb1/ruled-out.html#L162-L205) 列出 MSVC、glibc、LuaJIT 等约 1.07 万亿个候选，最高得分 44/918。 | 计数含多种布局和算法。918 是把重复开头只计一次的评分长度。不能据此排除一切基于时间的模型。 |
| 固定置换 | [我们第三轮的研究](https://github.com/1485878771/noita-eye-messages/tree/affdf3ce62b6ba70e97b624fdfab2f7a7ab8909b) 给出了共同初态下至少 42 个读牌位置的结果。[Grover](https://eyeyeye.ufffd.com/) 也有利用重复位置字母相同的额外假设排除单一洗牌的推导。 | 区分使用额外明文假设的证明与无明文下限。固定插回、依字符洗牌是不同模型。 |

## 本次实际核对过的数字

用 [Lumencrypt 转录](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/data/seq.json) 对照本地九条消息，1,036 个数字逐位一致。将首符号编号为 0，不错位、不补齐尾部，按 36 对消息比较。全长 338/3,887，从下标 25 起 76/2,987，从下标 50 起 31/2,087。三项与旧文献一致。

按 [Lumencrypt §35](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/RESEARCH.md#L1161-L1217) 再排除东一与西一、东四与东五两对，跳过各条首符号，从余下 34 对各自第一次分歧起计算距离。复算的是实测计数，没有重跑对方所有模型。

| 分歧后的距离 | 1–5 | 6–10 | 11–20 | 21–40 | 41–80 | 81 及以上 |
|---|---:|---:|---:|---:|---:|---:|
| 同位相等数 | 2 | 8 | 8 | 23 | 17 | 9 |
| 比较数 | 170 | 170 | 340 | 680 | 1,350 | 700 |

41 位起合计 26/2,050，约 1.27%，接近均匀随机的 1/83。辨别模型时需同时控制绝对位置和分歧距离。第 16 至 30 位可能包含公共格式，不能仅据上述数字断言密码在第 40 位重置。

## 哪些算力任务仍要先确认

[Noita_eyes 交接说明](https://github.com/lamia-zamia/Noita_eyes/blob/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/noita_research_handoff/HANDOFF.md) 和 [搜索清单](https://github.com/lamia-zamia/Noita_eyes/blob/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/noita_research_handoff/search_queue.json) 都以 12 月 13 日版本为准。下表区间含左端，不含右端。

| 生成器 | 区间 | 公开状态 |
|---|---|---|
| poro_2020、msvc1、msvc2 | [0, 100000000) | 旧目标已跑，限原生成器、单位初始牌序、支点 0 |
| msvc1、msvc2 | [1483228800, 1640995200) | 同上，已跑 |
| poro_2020 | [1512086400, 1603152000) | Tier 0 计划，91,065,600 个输入。交接包未启动真实密文搜索 |
| poro_round_legacy | [1, 1000001) | Tier 1 试跑计划。234899046 在其范围之外，已单独做过上文两组正文检查 |

即使数字区间相交，取整、初始排列、输出方向不同也不能视为同一次实验。反过来，相同取样和顺序下，普通 Park–Miller 状态域做一次预热相当于重编号，整域不需要重复扫。

## 可直接补给社区的材料

[Toboter 的相邻三联符求和观察](https://github.com/lamia-zamia/Noita_eyes/blob/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/docs/Noita%20Eye%20Glyphs%20_Progress_.md#L72) 在 [Lumencrypt §36](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/RESEARCH.md#L1233-L1244) 仍列为待评估。第一轮的 sums.py、family.py 已部分回答。

- 统一随机重编号能保留原始相等关系和零相邻重复。只统计四个标号互异的同位置比较，去掉因结构必然相同或必然不相同的情形。
- 预先指定模 83 的普通加法，保留次序并合并重复比较后，有 2,837 个比较、20 个相等。100,000 次重编号，单侧经验 p 约 0.00385。
- 若允许先从 82 个非零系数中挑相等数最少的一个，再把同样挑选过程用于每份对照，经验 p 约 0.319。普通整数和、模和、择优系数要分别报告，不能混成一种检验。
- 这是已有对照的查重结论。Toboter 的一句话没有完整列出同样的筛选、去重或取模规则，因此还不能宣称已逐项复现原观察。

## 下一轮优先问题

研究短语边界重置和由明文驱动的小幅洗牌能否用现有数据区分。先在检查过的模拟样本上比较两者，保留共同开头、三条消息同时相等的事件和两对长重复。只有新指标在模拟中确有区分力，才用于实际九条消息。若仍不可区分，记录证据不足，避免反复调参。

公开项目以外的动态请另看 [Noita 社区入口](https://noita.wiki.gg/wiki/Eye_Messages#Current_Progress)。本清单没有替任何社区认领任务或宣告优先权。

