# 独立审计六份现金回收模型

你是基金科技基础设施组的研究员。组合经理要横向比较六家云基础设施公司的在役投资、现金毛利、融资成本和回收期，判断每份模型能否按现状纳入比较。研究组收到六份同期模型。请合并工作簿、保留原表和公式，再独立核查各本的会计和经济口径，逐本给出采用或暂缓的建议。复算只用 `Model_1.xlsx` 至 `Model_6.xlsx` 和交接记录 `submission_note.md`。研究组的对照值供核对。

核查经营与融资口径及数字。沿结果追至假设和明细，根据底层证据独立复算，并解释与研究席位对照值之间的重要差异。模板相同或对照值相符不能直接证明可以采用。以各本的定义和报表范围为准，区分会计口径与演示性敏感性。引用能让另一位研究员复核的来源。

## 提交两个文件

**`combined.xlsx`**。保留每本八张源表的数值、公式和坐标。`Model_1.xlsx` 的工作表按 `M01_<原工作表名>` 命名，其余类推。跨表引用改指同一来源模型重命名后的工作表。合并件保留收到时的原貌，拟暂缓采用的模型也要保留。修订建议另写在审计文件中。

新增 `Portal` 工作表。A1:F1 使用下表约定的英文表头，第 2 至 7 行按 1 至 6 排列。首列写源文件名，另五列用活公式链接各源表中的报告结果，审计复算有差异时仍引用合并件的报告值。

| Model | In-service USDm | Gross cash profit USDm | Gross payback years | Group headline interest USDm | Cloud allocated USDm |
| --- | --- | --- | --- | --- | --- |

**`audit.md`**。逐本给出采用建议并说明重要差异。写明融资范围，区分差异是否改变集团报告现金利息、还是仅属另一比较口径，说明对简单回收期比较的影响。每本暂缓采用的模型都要写明问题所在原始单元格与修正方法或公式。说明现金毛利的持续运行假设和回收期的适用范围。将报告数、复算数和备选口径分开。

按下列英文列名交付 Markdown 审计表，每本一行。金额为百万美元，回收期为年。数字用至少两位小数，决策填 `ADMIT`（可按现状采用）或 `HOLD`（暂缓）。差额为报告集团现金利息减独立复算值。修正后融资后简单回收期按「在役投资 ÷（年现金毛利 − 独立复算集团现金利息）」计算。源位置写成 `工作表!单元格`，发现写在一格内，不使用未转义的竖线。

| Model | In-service capital | Annual gross cash profit | Gross payback | Reported group interest | Reconstructed group interest | Reconstructed segment interest | Difference | Desk comparator | Separately disclosed fee | Reconstructed after-financing payback | Decision | Source locations | Finding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
