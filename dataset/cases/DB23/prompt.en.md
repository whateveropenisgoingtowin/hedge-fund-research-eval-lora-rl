# Cash payback audit for six cloud infrastructure companies

The portfolio manager wants to compare in-service investment, gross cash profit, financing costs and cash payback across six cloud infrastructure companies. Consolidate the six workbooks for the same period and independently audit their calculations. Decide which models can go into the comparison as received and which should be put on hold. Deliver a combined workbook and a separate audit.

## What to verify

Recalculate from `Model_1.xlsx` through `Model_6.xlsx`. The handoff note, `submission_note.md`, gives the research desk’s comparison figures. Use them to investigate differences. A shared template or a matching comparison figure alone is insufficient to recommend admission.

Trace reported results to their assumptions and detailed schedules. Apply each model’s definitions and reporting scope when checking operating figures and financing costs. Distinguish accounting measures from illustrative sensitivities and cite evidence another analyst can use to check the work.

## Deliverable 1 · Combined workbook

Submit **`combined.xlsx`**. Combine all eight sheets of each workbook, preserving the source values, formulas and coordinates. Name copied tabs from `Model_1.xlsx` as `M01_<original sheet name>`, and apply the same prefix rule to the other models. Redirect cross-sheet formulas to the renamed tabs within the same model. Include every model, including those placed on hold. Record proposed corrections in the audit.

Add a `Portal` tab with these headers in A1:F1 and Models 1–6 on rows 2–7. Use the source basename in the first column. Link the remaining five cells with live formulas to reported outputs in the consolidated sheets, even when the audited figures differ.

| Model | In-service USDm | Gross cash profit USDm | Gross payback years | Group headline interest USDm | Cloud allocated USDm |
| --- | --- | --- | --- | --- | --- |

## Deliverable 2 · Independent audit

Submit **`audit.md`**. Recommend whether to use each model. Explain which material differences affect reported group cash interest, which reflect an alternative financing measure, and how they affect the simple payback comparison. State the assumed annual cash run rate and the scope of the payback measure. Distinguish reported, reconstructed and alternative amounts. For each model on hold, identify the source cell and give a correction method or formula.

- Use the headers below and one row per model. Amounts are in USD millions and payback is in years. Use plain decimals with at least two decimal places.
- Enter `ADMIT` or `HOLD`. The difference is reported group cash interest minus independently reconstructed group cash interest.
- Calculate corrected after-financing simple payback as in-service capital divided by (annual gross cash profit minus independently reconstructed group cash interest).
- Cite source locations as `Sheet!Cell`. Keep each finding in one cell and escape any pipe characters.

| Model | In-service capital | Annual gross cash profit | Gross payback | Reported group interest | Reconstructed group interest | Reconstructed segment interest | Difference | Desk comparator | Separately disclosed fee | Reconstructed after-financing payback | Decision | Source locations | Finding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
