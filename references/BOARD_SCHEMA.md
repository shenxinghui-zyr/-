# 榜单字段标准（Board Schema）

所有每日快照（`data/daily/YYYY-MM-DD.md`）必须按本标准的字段结构记录，确保跨日可比、可分析、可沉淀。

## 一、基础字段（必填）

| 字段 | 类型 | 说明 | 示例 |
|---|---|---|---|
| `rank` | int | 当前榜单排名 | 12 |
| `title` | string | 剧名 | 《逆袭狂少》 |
| `platform` | string | 所属平台 | 红果 / 抖音 / 快手 / 剧点 |
| `genres` | list[string] | 题材标签（参见 GENRE_TAGS.md） | ["战神", "逆袭"] |
| `heat` | number | 热度值（平台口径，越大越热） | 8230.5 |
| `delta_rank` | int | 相对昨日的排名变化（+ 表示上升） | +8 / -3 / NEW |
| `first_seen` | date | 首次上榜日期 | 2026-05-30 |
| `tags` | list[string] | 平台自带标记 | ["新剧", "评分9.6", "独播"] |

## 二、深度字段（必填 — 截图可见时必须记录）

| 字段 | 类型 | 说明 | 分析价值 |
|---|---|---|---|
| `cast` | list[string] | 主演 | 识别演员号召力、CP 效应 |
| `rating` | number | 评分（如 9.6） | 质量信号 vs 热度是否匹配 |
| `favorites` | number | 收藏数（万） | 用户留存意愿 |
| `likes` | number | 点赞数（万） | 传播爆发力 |
| `is_new` | boolean | 是否标"新剧"绿标 | 平台流量扶持信号 |
| `is_sequel` | boolean | 是否续作（标题含"2/3/第二季"） | IP 系列化程度 |
| `premiere_date` | date | 首播日期 | 计算在榜天数、生命周期 |
| `episodes` | int | 总集数 | 判断内容体量 |
| `paywall_ep` | int | 付费卡点集数 | 商业化节奏 |

## 三、衍生分析字段（每日自动计算）

| 字段 | 类型 | 计算方式 | 分析价值 |
|---|---|---|---|
| `days_on_board` | int | 今日 - first_seen | 生命周期阶段 |
| `heat_vs_top1` | number | heat / Top1 heat * 100% | 头部集中度 |
| `engagement_rate` | number | likes / favorites | 互动效率 |
| `genre_tier` | string | 根据 GENRE_TAGS.md 分级 | 题材趋势追踪 |
| `momentum_score` | number | 综合 rank 变化 + heat 变化 | 上升动能 |

## 四、快照文件结构（增强版）

`data/daily/YYYY-MM-DD.md` 推荐结构：

```markdown
# 红果榜单快照 — YYYY-MM-DD

## 元信息
- 采集时间：HH:MM
- 数据源：[用户截图 / 链接 / 脚本抓取]
- 采集人：
- 榜单范围：Top 50 热播 + 飙升榜 Top 20 + 新剧榜 Top 20
- 截图张数：N

## 一、Top 50 热播榜（完整字段）
| rank | title | genres | heat | delta_rank | cast | rating | favorites | likes | is_new | is_sequel | premiere_date | tags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

## 二、飙升榜
| rank | title | delta_rank | heat | genres | momentum_score |
|---|---|---|---|---|---|

## 三、新剧榜
| rank | title | premiere_date | heat | genres | days_on_board |
|---|---|---|---|---|---|

## 四、题材深度分析

### 4.1 题材分布矩阵
| 题材 | 上榜数 | 平均热度 | 最高排名 | 新剧占比 | 续作占比 | 平均评分 |
|---|---|---|---|---|---|---|
| 都市爱情 | 10 | 6200 | 1 | 40% | 20% | 9.2 |
| ... | | | | | | |

### 4.2 头部集中度
- Top 1 热度：XXXX 万
- Top 3 平均热度：XXXX 万
- Top 10 门槛：XXXX 万
- Top 1 vs Top 10 倍数：X.X 倍

### 4.3 互动效率分析
| 剧名 | 收藏 | 点赞 | 互动率 | 评级 |
|---|---|---|---|---|
| ... | ... | ... | ... | 高/中/低 |

## 五、异常与信号

### 5.1 黑马识别
- 排名上升 >20 位：
- 热度暴增 >50%：
- 新剧冲榜（3 天内进 Top 10）：

### 5.2 异常标记
- 评分与热度倒挂（评分 <8.5 但热度 Top 10）：
- 收藏极低但热度高（疑似刷量）：
- 续作表现不及前作：

### 5.3 平台信号
- "新剧"绿标分布：X 部在 Top 20
- 评分展示率：X% 的剧有评分
- 独播/付费标记分布：

## 六、采集摘要
- 共采集 N 部
- 覆盖 M 个题材
- 新剧 X 部，续作 Y 部
- 平均评分：X.X
- 异常：xxx
```

## 五、校验规则

- `rank` 必须唯一（在同一榜单内）
- `delta_rank` 为 `NEW` 表示今日新上榜
- `genres` 至少 1 个标签，必须来自 `references/GENRE_TAGS.md`
- `heat` 缺失时记为 `null`，不记为 0
- `rating` 范围 0-10，异常值标记
- `favorites` / `likes` 必须与截图一致，单位统一为"万"
- `is_new` / `is_sequel` 必须基于截图客观判断

## 六、数据来源说明

- **用户截图**：记录"用户提供"+ 截图保存路径
- **链接**：记录 `source_url` 字段
- **手动输入**：记录"用户口述"+ 输入时间
- **脚本抓取**：记录脚本名+运行时间

每种来源都要在元信息中注明，确保数据可追溯。
