# Independently audit six cash-payback workbooks

You cover cloud infrastructure for an investment fund. The portfolio manager wants to compare in-service investment, gross cash profit, financing costs and cash payback across six companies. The research team received six workbooks for the same period and needs to know which models are fit to use as received. Consolidate the workbooks with the original schedules and formulas intact, then independently audit each model’s accounting and economic basis. Use `Model_1.xlsx` through `Model_6.xlsx` and the handoff note (`submission_note.md`) for the recalculation. The desk’s comparator figures are starting points.

Assess the operating and financing bases as well as the arithmetic. Trace reported figures to their assumptions and detailed schedules, recompute from the underlying source evidence, and explain important differences against the desk comparators. Shared layout or a matching comparator does not settle admissibility. Use each source workbook's definitions and reporting scope. Distinguish accounting measures from illustrative sensitivities. Use concise evidence that another analyst can follow.

## Submit two files

**`combined.xlsx`**. Preserve all source values, formulas and coordinates on all eight working sheets of every source workbook. For source model `Model_1.xlsx`, name the copied tabs `M01_<original sheet name>`, and follow the same prefix rule for the other files. Redirect each internal cross-sheet reference to its renamed tab within the same originating model. Retain the handoff as received, including any model you recommend holding. Keep proposed repairs in the audit.

Add a `Portal` worksheet with the following six headers in A1:F1 and Models 1–6 in rows 2–7. The first column holds the source basename. The five resulting figures should link live to the reported outputs in the retained sheets, even where the audit differs from the submitted figure.

| Model | In-service USDm | Gross cash profit USDm | Gross payback years | Group headline interest USDm | Cloud allocated USDm |
| --- | --- | --- | --- | --- | --- |

**`audit.md`**. Give a recommendation for all six workbooks and explain material differences. State the financing basis, whether a difference changes reported group cash interest or arises from an alternative measure, and how it affects the simple payback comparison. For each hold, identify the source address and repair the calculation in your proposed method or formula. Explain what the assumed cash run rate and payback do and do not measure. Keep reported, reconstructed, and alternative amounts distinct.

Include one Markdown table row per source workbook under these headers. Amounts are USD millions except payback, which is in years. Use plain decimal numbers with at least two decimals and `ADMIT` or `HOLD` for the decision. The difference is reported group interest minus independently reconstructed group interest. Calculate corrected after-financing payback as in-service capital divided by (annual gross cash profit minus reconstructed group interest). Give source locations as `Sheet!Cell` and keep the finding in a single cell without unescaped pipes.

| Model | In-service capital | Annual gross cash profit | Gross payback | Reported group interest | Reconstructed group interest | Reconstructed segment interest | Difference | Desk comparator | Separately disclosed fee | Reconstructed after-financing payback | Decision | Source locations | Finding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
