![Hedge Fund Research Eval — LoRA RL for investment research. Research brief, scored task, LoRA update.](assets/figures/readme-cover.png)

**[Browse the six research tasks](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/dataset/en.html) · [中文阅题](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/dataset/index.html)**

[English technical report](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/) · [中文技术报告](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/zh.html) · [Interactive walkthrough](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/demo.html) · [中文演示](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/demo.zh-CN.html)

## Training design

We used LoRA reinforcement learning to fine-tune **DeepSeek V4.1 Flash 1017** on tasks adapted from hedge fund research assignments. The experiment tested whether rewards based on calculations, evidence, and analyst review could improve deliverables on other assignments. The run completed **8 updates**, using **112 trajectories in 32 optimizer groups**.

One assignment asked the model to merge six infrastructure payback workbooks and independently check the financing costs. The reward separately checked live formulas and whether the audit caught double-counted financing costs. Another assignment asked the model to rebuild a supply-chain shortlist, then revise it after a follow-up without losing evidence-backed entries. The walkthrough traces the first submission, follow-up, and reward for that second workflow. [See the training evidence](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/demo.html#training)

## Held-out evaluation

On 18 tasks held out of this training run, the adapter recorded **9 wins, 4 ties, 4 losses, and 1 unresolved comparison** against the base model. Three losses were severe. Each model ran each task once, and two model reviewers compared anonymized deliverables. The pairwise result and the number of deliverables ready to use measure different outcomes.

![Paired evaluation on 18 tasks. Nine wins, four ties, four losses, one unresolved. Three losses were severe. Internally usable deliverables were 7 of 12 for base and 8 of 12 for the adapter. Both scored 0 of 6 on external tasks.](assets/figures/eval.en.png)

## Public task materials

The dataset includes six bilingual briefs and de-identified exhibits, from cash-payback models and EV/EBIT comparisons to supply-chain screening, expert interviews, and IPO disclosure checks. The training version of each task contributed to an optimizer update. The task viewer includes the briefs and exhibits. The data index links to the underlying files and per-task optimizer records. [Open the dataset index](dataset/README.md)

这六道公开题来自实际入训任务，涵盖现金回收模型、跨市场估值、标的筛选、专家访谈和招股书核验。阅题界面可直接查看中英文题面和脱敏后的附件。

Thanks to [Trajectory](https://www.trajectory.ai/) for the managed infrastructure and trial credits that supported the experiment.

Code is available under the [MIT License](LICENSE). The report and synthetic data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
