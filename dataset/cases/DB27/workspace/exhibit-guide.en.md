# Reading the screening exhibits

Each line of a JSONL file is one record. `t` is the security ID, `last` the close, `mcap` market cap in USD, and `ath` the all-time high. `ret6m`, `ret3m`, `dist_1yhi` and `dist_ath` are percentages. Issuer names end in the numeric part of their security IDs. The exhibits retain the original labels. The sector labels translate to industrial automation, semiconductors, software, utilities, transportation, medical devices, data centers and retail.

| Exhibit group | Contents |
| --- | --- |
| 筛选管线 | Screen rules and usable daily price records. |
| 筛选产出 | Current run log and export in raw and displayed form. |
| 前一轮 | June 22 relative-strength snapshot and a separate June 23 fragility snapshot. |
| 组合与纪律 | Screening and manual review discipline. |

## Translated narrative notes

These are the observations in `叙事底稿/脆弱叙事案例复盘_20260623.md`.

| Category | Evidence |
| --- | --- |
| Order execution risk | The SIM001 rally hinges on reservations with no confirmed shipment. SIM014 depends on one customer and still needs technical acceptance. |
| Capacity execution risk | SIM003 trades on expansion expectations while its third line still awaits acceptance. SIM018 lacks a formal power supply commitment. |
| Valuation ahead of fundamentals | SIM005 assumes future revenue growth well above recent actuals. SIM010's repricing assumes multiyear share gains. |
| Temporary pricing | SIM007's price increase partly reflects a temporary competitor supply disruption. The channel price recovery for SIM020 has yet to enter long-term agreements. |
