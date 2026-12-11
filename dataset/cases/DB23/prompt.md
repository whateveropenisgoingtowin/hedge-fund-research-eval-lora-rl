# 六家公司的现金回收模型审计

组合经理要比较六家云基础设施公司的在役投资、现金毛利、融资成本和回收期。请把六份同期模型并入一本工作簿，再逐家审计计算，判断哪些模型可直接纳入比较、哪些应暂缓。交付一份合并工作簿和一份独立审计记录。

## 如何核查

以六份工作簿 `Model_1.xlsx` 至 `Model_6.xlsx` 为复算依据。随题交接记录 `submission_note.md` 列有研究组的对照值，用来核对差异。模板相同或对照值一致，单独都不足以支持采用。

沿报告结果追到假设和明细。按各模型的定义和报表范围，分别核查经营数据和融资成本，区分会计口径与演示性敏感性。说明复算如何得出结论，让另一位研究员能按定位复核。

## 交付一 · 合并工作簿

提交 **`combined.xlsx`**。把每本的八张表全部并入，保留原表数值、公式和坐标。`Model_1.xlsx` 的工作表按 `M01_<原工作表名>` 命名，其余类推。将跨表公式改指同一模型中重命名后的工作表。暂缓采用的模型也完整并入，修正建议写在审计记录中。

新增 `Portal` 汇总表。用以下英文列名填 A1:F1，第 2 至 7 行按模型 1 至 6 排列。首列填源文件名，另五列用活公式链接合并件里的报告值。审计复算有差异时，汇总表仍链接报告值。

| Model | In-service USDm | Gross cash profit USDm | Gross payback years | Group headline interest USDm | Cloud allocated USDm |
| --- | --- | --- | --- | --- | --- |

## 交付二 · 独立审计记录

提交 **`audit.md`**。逐家给出采用建议，解释重要差异是否影响集团报告现金利息、是否来自另一融资口径，以及对简单回收期比较的影响。说明年现金毛利的持续运行假设和简单回收期的适用范围。分别列明报告值、独立复算值和备选口径。对每个暂缓采用的模型，注明问题单元格与修正方法或公式。

- 每本模型一行，使用下表英文列名。金额单位为百万美元，回收期单位为年，数字至少保留两位小数。
- 决策填 `ADMIT`（可直接采用）或 `HOLD`（暂缓）。差额等于报告集团现金利息减独立复算集团现金利息。
- 修正后融资后简单回收期按「在役投资 ÷（年现金毛利 − 独立复算集团现金利息）」计算。
- 来源写成 `工作表!单元格`。审计发现写在一格内，避免未转义的竖线。

| Model | In-service capital | Annual gross cash profit | Gross payback | Reported group interest | Reconstructed group interest | Reconstructed segment interest | Difference | Desk comparator | Separately disclosed fee | Reconstructed after-financing payback | Decision | Source locations | Finding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
