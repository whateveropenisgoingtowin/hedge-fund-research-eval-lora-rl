# Hedge Fund Research Eval — LoRA RL tasks

**[Open the English task viewer](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/dataset/en.html) · [打开中文阅题界面](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/dataset/index.html)**

Each package starts with a bilingual research brief that defines the decision, evidence and deliverables. The public materials have been de-identified. DB22 and DB27 retain exhibits from the historical run. The other four cases use reconstructed exhibits. The table records optimizer admissions for the historical versions in the December 10, 2026 Trajectory run.

| Task | Research deliverable | Historical optimizer admission |
| --- | --- | --- |
| [DB22 · Supply-chain shortlist](cases/DB22/prompt.en.md) | Rebuild a listed-company shortlist, then revise it after a follow-up. | Step 5 · 1 group · 2 trajectories |
| [DB23 · Six-workbook cash-payback audit](cases/DB23/prompt.en.md) | Deliver a live consolidated workbook and an independent audit of financing and payback. | Steps 1 and 5 · 2 groups · 8 trajectories |
| [DB50 · Regional EV/EBIT reconciliation](cases/DB50/prompt.en.md) | Recompute regional medians from a frozen issuer panel and justify which records and quotes govern the result. | Steps 2 and 6 · 2 groups · 8 trajectories |
| [DB27 · Equity-screen coverage reconciliation](cases/DB27/prompt.en.md) | Reconcile the screening funnel and produce a source-backed provisional shortlist. | Steps 4 and 8 · 2 groups · 7 trajectories |
| [DB74 · Inference-economics expert interview](cases/DB74/prompt.en.md) | Draft and revise two spoken questions and a methodology card for power and cost metrics. | Steps 4 and 8 · 2 groups · 5 trajectories |
| [DB70 · Audit four versions of an IPO disclosure](cases/DB70/prompt.en.md) | Verify disclosure changes, identify first disclosures and reconcile share and proceeds figures. | Step 5 · 1 group · 3 trajectories |

[Per-task training evidence](training-evidence.json) records the admission counts. For the two-stage tasks, give the learner the brief and workspace first. Seal its initial submission and then provide the separate [DB22](follow-ups/DB22.en.md) or [DB74](follow-ups/DB74.en.md) follow-up. The six public packs contain learner-facing materials and handoffs. Gold answers and scorer controls for those six stay in the separate review workflow.

To try scoring, use the smaller [interactive walkthrough](../demo.html) and its [local replay](workflow/README.md). It includes an authored correct answer, constructed error replays and an executable reward. The earlier [lightweight runnable demos](small-demos.md) are also available.

## 中文导读

六道题均对应 2026 年 12 月 10 日 Trajectory 训练中实际进入优化器的任务。中英文题面均交代研究背景、决策问题、证据和交件要求。公开题面和附件已脱敏。DB22、DB27 沿用实际入训底稿，其余四题使用重建底稿。DB22 与 DB74 的[第二轮追问](follow-ups/)单列，首轮交件封存后再读。想体验提交、追问和评分，可运行与六题分开的[互动演示](../demo.zh-CN.html)。
