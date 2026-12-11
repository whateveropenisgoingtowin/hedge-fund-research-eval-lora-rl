# 塔尔维克通道系统 · 自动披露追踪快照

版本轴 · 首版 2031-09-04 → 修订 1 2031-09-19 → 修订 2 2031-10-07 → 定稿 2031-10-14。这是抽取结果，抽取口径可能随版面变化。金额均为美元。

## 股本与稀释

### 轨 B · 头条事实跨版本

| 抽取条目 | 首版 V1 | 修订 1 V2 | 修订 2 V3 | 定稿 V4 | 迁移标记 |
|---|---:|---:|---:|---:|---|
| A 类折算后在外股数 | 126,438,720 | 126,681,135 | 126,681,135 | 126,681,135 | 数值改 |
| B 类折算后在外股数 | 119,593,260 | 119,329,120 | 119,329,120 | 119,329,120 | 数值改 |
| 折算后普通股合计（计算列） | 246,031,980 | 246,010,255 | 246,010,255 | 246,010,255 | 数值改 |
| 期权已可行权股数 | 留白 | 5,603,050 | 5,603,050 | 5,603,050 | 留白→定稿 |
| 未归属 RSU | — | 1,307,230 | 5,012,690 | 5,012,690 | 数值改 |
| 未结算创始人奖励 | — | 99,617,540 | 99,617,540 | 99,617,540 | 未变 |

检索锚点含 Cap table、Equity Plans、outstanding、unvested、exercisable。最新命中优先。

## 治理与奖励

### 轨 B · 头条事实跨版本

| 抽取条目 | 首版 V1 | 修订 1 V2 | 迁移标记 |
|---|---:|---:|---|
| 创始人业绩型限制股股数 | 18,367,540 | 99,617,540 | 数值改 |
| 受控公司标记 | 是 | 是 | 未变 |

## 解禁档期

### 轨 A · 含数字的匹配片段

股数命中按行取最大值，可能跨摘要、正文或备选日期重复。输出以 Class A equivalents 计。

### 轨 B · 头条事实跨版本

| 抽取条目 | 首版 V1 | 修订 1 V2 | 修订 2 V3 | 定稿 V4 | 迁移标记 |
|---|---:|---:|---:|---:|---|
| 已定值解禁股数合计（粗） | 留白 | 留白 | 27,475,500 | 21,371,000 | 留白→定稿 |
| 一般禁售剩余股数 | 留白 | 留白 | 未量化 | 未量化 | 仍留白 |

## 融资史

### 轨 B · 头条事实跨版本

| 抽取条目 | 首版 V1 | 修订 1 V2 | 迁移标记 |
|---|---:|---:|---|
| 独立融资轮次 | 9 | 8 | 数值改 |
| 累计融资额 | 留白 | 730,000,000 | 留白→定稿 |

辅助查询同时检索 equity value、closing、issuance、certificate 和 subscription。原始记录未输出逐笔现金及融资轮归类。

## 发行摘记

### 轨 B · 头条事实跨版本

| 抽取条目 | 首版 V1 | 修订 1 V2 | 修订 2 V3 | 定稿 V4 | 迁移标记 |
|---|---:|---:|---:|---:|---|
| 封面承销表所示单价 | 留白 | 留白 | 留白 | 24.60 | 留白→定稿 |
| 封面承销表所示主发行毛额 | 留白 | 留白 | 留白 | 362,112,000 | 留白→定稿 |

该提取器只扫描封面表格的数值格。

## 关联交易索引

修订 1 对手方索引新增 `fenrill_band` 和 `alder_tern`。索引按原始交易标签保存，未进行实体归并。

## 风险因素演变

风险账本标签 `company_specific`，比较首版 V1 与修订 1 V2。

> 新增 100 条 / 删除 109 条 / 保留 75 条（改写保留 0）

新增文本样例

- metered power, process-water access and fiber access at each depot.
- A customer can activate the data link while keeping voice dispatch on its prior managed
- A grounding ring or antenna foundation can become part of the depot under local lease rules.
- A large terminal may get a bundled quote from a warehouse operator that already supplies

删除文本样例

- energy and fiber access at each depot.
- A customer can activate the data link while keeping voice dispatch on its
- A grounding ring or antenna foundation can become part of the depot under
- A large terminal may get a bundled quote from a warehouse operator that

采集以转换稿中的显示块为输入。跨块标题拼接未开启。统计口径不限于粗体行。
