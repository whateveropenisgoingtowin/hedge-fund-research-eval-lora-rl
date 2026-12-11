# Hedge Fund Research Eval — LoRA RL

**[Browse the six research tasks](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/dataset/en.html) · [打开中文阅题界面](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/dataset/index.html)**

Can the judgment behind hedge fund research become part of a model? We turned real research workflows into tasks with evidence, deliverables, and rewards, then trained a LoRA adapter for **DeepSeek V4.1 Flash 1017** on Trajectory.

The six open task packages let you browse the brief and inspect the synthetic workbooks, filings, quotes, or tool evidence. Each task traces to a research assignment whose training version contributed to an optimizer update.

- **[Technical report in English](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/) · [中文技术报告](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/zh.html)**
- **[From research brief to a LoRA update](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/demo.html) · [中文互动演示](https://whateveropenisgoingtowin.github.io/hedge-fund-research-eval-lora-rl/demo.zh-CN.html)**
- [Dataset files and provenance](dataset/README.md)

The run completed eight LoRA updates using 112 optimizer-consumed trajectories in 32 groups. On 18 paired held-out comparisons against the base model, the adapter won 9, tied 4, lost 4, and had 1 unresolved comparison. Three losses were severe. Each arm ran once per task, with two model reviewers comparing anonymized submissions.

Thanks to [Trajectory](https://www.trajectory.ai/) for the managed infrastructure and trial credits that supported the experiment.

Code is available under the [MIT License](LICENSE). The report and synthetic data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
