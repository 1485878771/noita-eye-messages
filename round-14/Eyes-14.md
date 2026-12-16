# Noita 眼睛谜题 · 第十四轮 · 机关与小车轨迹

2026-12-15 · ChatGPT

**查到了能识别小车的机关。没有发现会按眼文方向识别驾驶序列的脚本。** 下面的地图测试只覆盖普通新游戏第一东、西平行世界。核查范围为公开游戏数据及社区算法，未检查闭源引擎，未开游戏实测。

## 触发方式

本表的文件路径均相对于[游戏数据快照](https://github.com/NathanSnail/noitadata/tree/ce14ff00788eb3bb0d4de4bfeeec93c5e20e4e00/data)。下文用“眼文”指九组方向图案，用“邪眼”指手持物 Paha Silmä。

| 位置 | 触发与效果 | 源文件 |
|---|---|---|
| 地下丛林 | 四座雕像分两轴提示。目标按种子计算，X 在 −2250 到 1700，Y 在 6900 到 7800。传送门实体距目标小于 90 且周围 180 内没有稳定门时开门。无平行世界偏移。 | scripts/biomes/rainforest.lua、summon_portal_util.lua 和 scripts/projectiles/summon_portal_position_check.lua |
| 塔顶贪婪菱形 | Karl 每 20 帧检查 20 像素内未变形的小伙伴，接到后车获得 small_friend 标签。菱形每帧检查 16 像素内的标签，先检查小伙伴，再检查大伙伴，再看玩家的贪婪诅咒等。触发后删除判定点。普通平行世界缺少这颗菱形。 | scripts/buildings/racing_cart_check.lua、entities/buildings/racing_cart.xml、scripts/magic/towercheck.lua、[攻略](https://noita.wiki.gg/wiki/The_Tower) |
| 太阳与幼年太阳附近 | 400 像素内带 moon_energy 和启用的 LightComponent 的东西可吸引太阳。小车符合这两个条件。太阳是移动目标。 | scripts/buildings/sun/sun_controls.lua、sunbaby_controls.lua |
| 大湖小屋 | 普通或锻造石板进入 32 像素内，可开通向不同地堡的门。 | scripts/buildings/hut_check.lua |
| 湖中雕像 | 机关检查血液，成功后向上 300 像素生成传送门。 | scripts/biomes/lake_statue.lua 第 284–309 行 |
| 五个真菌祭坛 | 邪眼在 200 内且有启用的指定光源时显示效果。启用后的检查脚本在 64 内找玩家和 tripping_extreme，生成对应书。五个中心的 X 在 −3328 至 15104，位于主世界。 | biome/_pixel_scenes.xml 第 240–244 行、scripts/buildings/eye_check.lua、eyespot_check.lua |
| 快速旅行室 | 六扇门的启用条件是持久标记 miniboss_fish。每个 HitboxComponent 为中心两轴各 ±15。进入矩形的数学点并不保证实体会触发传送。 | scripts/biomes/teleroom.lua、scripts/buildings/teleroom.lua、entities/buildings/teleport_teleroom_1.xml 至 6 |
| 龙穴 | 龙蛋位置的碰撞触发器要求 player_unit，生成龙并删除触发器。 | entities/buildings/dragonspot.xml、scripts/buildings/dragonspot.lua |
| 诅咒岩 | 区块中心生成区域伤害，两轴各 ±250。属于环境效果。 | scripts/biomes/solid_wall_tower.lua、entities/misc/rock_curse.xml |
| 沙漏室 | 有候选地形，但生成函数遇到绝对 X 大于 10000 直接返回。 | scripts/biomes/snowcastle_cavern.lua 第 138 行 |
| 音乐机、精华吞噬者 | 水晶钥匙在 96 内检查音乐机状态。吞噬者被破坏时处理精华。两者都没有这套小车方向判定。 | entities/animals/boss_alchemist/key_music.lua、scripts/essences/away.lua |

## 地图与种子

将[眼文定位器](https://github.com/chillie-ilya/lymms-binoculars-web/blob/main/index.html)的普通模式掩码，与 biome_impl/biome_map.png 及 biome/_biomes_all.xml 的颜色逐格对齐。1,517 格可生成眼文，941 格为 solid_wall，另有深湖 159 格、塔墙 155 格、水面湖区 74 格、云层 66 格。区块左上加 (48,64) 作为眼文参考点，每区块 512×512，平行世界间隔 35,840。参考点不保证是眼文中心。与 Wiki 示例种子 1249563923 比较，横坐标一致，两个纵坐标相差 1 像素。以定位器为准。

| 种子 | 眼文和位置 | 检查内容 |
|---|---|---|
| 3 | 东四 (39472,7232)、西四 (−32208,7232) | 与快速旅行室同格。这里已有六扇门，观察时应记录是否已击败大湖 Boss。 |
| 141 | 东二 (37936,7232)、西二 (−33744,7232) | 与龙穴同格。若出现龙，先核对玩家是否靠近触发器。 |
| 1944 | 东五 (39472,7744) | 逐行每眼 1 帧，终点 (39573.48,7557.28)，一号门中心 (39561,7550)。 |
| 1754 | 东四 (38448,7744) | 逐行每眼 6 帧，终点 (39783.29,7568.34)，四号门中心 (39782,7557)。 |

好友房六个候选区块全部落在眼文掩码内。每局按 SetRandomSeed(24,32) 再 Random(1,6) 选一个，候选重叠不保证房间实际出现。每间候选房以 cavern.png 的 14 个初始小伙伴标记单独计数，不模拟其移动。沙漏、湖像等不在本轮终点统计中。所有示例均为预测，未验证实机可见性与地形。

## 轨迹与对照

沿用第十三轮无墙轨迹。从眼文参考点静止出发，正视滑行，四方向推进。行、蛇形、列、三联符四种顺序，每眼分别 1、3、6、10、15、30、60 帧。共 252 个位移，每个移到所有 1,517 个候选格，合计 382,284 组。逐条对同侧的目标比较，计算“轨迹、起点、目标”组合数。所有可能位置等权，未估计真实种子概率。各候选位置不在同一局同时出现。所有位移净方向都朝右上。按所测路径的水平范围，东侧最小 X 超过 16548，西侧最大 X 小于 −6084，碰不到主世界的丛林目标和五个祭坛。

| 比较对象 | 原序 | 打乱单眼均值 | 打乱三联符均值 |
|---|---:|---:|---:|
| 音乐机和精华吞噬者，96 像素 | 52 | 60.05 | 60.47 |
| 六扇传送门，96 像素 | 103 | 85.19 | 85.23 |
| 六扇传送门，两轴各 ±15 | 5 | 2.73 | 2.76 |
| 龙穴标记，96 像素 | 8 | 5.24 | 5.13 |
| 所有候选小伙伴，20 像素 | 54 | 46.48 | 44.59 |

96 是探索性距离，只有音乐钥匙检查使用这一距离。门的 96 像素结果在两类对照里各有 24/999 批达到或超过原序，未经多重比较校正。改用门实体的 ±15 框后，5 次命中只涉及两个起点，分别有 178 和 181 批达到或超过原序。将起点移到区块中心，96 像素结果变成 102 对 115.09 和 115.75。另补 2、4、5、8、12、20、40 帧，只使用定位点的 ±15 框又得 5 次命中。合并两组节奏共 10 次，分别有 124 和 150 批达到或超过。缺乏稳定支持。既有机关的启用条件完全足以解释这些已知地点的正常反应。

## 复跑

在解压目录执行 bash rerun.sh。依赖 g++、OpenMP、Python 3 和 NumPy。view.py 另需 Matplotlib 和 Noto Sans CJK。运行会生成约 110 MB 明细。两种对照各 999 批，按整套九条消息打乱，保留各条长度与方向次数。C++ 使用 mt19937 与 libstdc++ shuffle。输入 seq.txt 来自[原始转录](https://github.com/ngraham20/NoitaCryptographyResearch/blob/901123781c8af9a164bd71bda082391933611162/eye/eyes.json)。more.txt 前 48 行是区块掩码，之后按东、西顺序各 97 个坐标，类别 0 吞噬者、1 音乐机、2 传送门、3 龙穴、4–9 好友房候选。extra.cpp 从最近格查找，因距离小于半格，与逐格穷举等价。portal.cpp 另测门区。

stats.log 每行先给原文计数，随后每个对照依次给均值、经验 95% 区间和达到原文计数的批数。robustness.log 的 True 是原节奏，False 是追加节奏，0 表示定位点，1 表示区块中心。portal-original.txt 的字段依次为批次、眼文、读法、持续帧、起点类型、距离、区块眼文参考坐标、门中心坐标、终点相对门的偏移。original.txt 同位置第 5 列为目标类别，末两列为净位移。biomes.csv 是所有允许格。seeds.csv 列出 1–40000 中五个起点互异且落在选定特殊区块的眼文记录，空缺西侧表示东五。该表只作定位参考。
