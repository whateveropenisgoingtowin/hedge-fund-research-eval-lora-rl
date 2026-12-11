# Fine-Tuning DeepSeek V4.1 Flash 1017 for Investment Research Tasks with LoRA RL

*Hedge Fund Research Eval — LoRA RL technical report · December 11, 2026*

An eight-step LoRA RL checkpoint for DeepSeek V4.1 Flash 1017 won **9 of 18** paired investment research and spreadsheet tasks against the base model. The other pairs yielded **4 ties, 4 losses and 1 unresolved comparison**, with **3 severe regressions** in the adapter arm. Both arms used the same tool environment and ran each task once. On the 12 internal tasks, both model reviewers rated 8 adapter outputs and 7 base outputs usable. On the six external spreadsheet tasks, neither arm produced a usable workbook. The result shows where this checkpoint changed the work and why it fell short of reliable adoption.

## Research tasks and training data

This study trains a tool-using model to produce investment research deliverables from fixed source packets. The model reads documents and data, performs calculations, edits workbooks and submits the actual files. Tasks target behaviors such as reconciling measures across reporting periods, tracing a formula through a workbook, and linking a claim to the source that supports it. Some assignments add a follow-up that requires revising the initial work while preserving the parts that remain correct.

The training roster comprised 25 tasks derived from 21 source families. Nine retained a follow-up stage. The experiment started from the managed DeepSeek V4.1 Flash 1017 base configuration with no parent adapter. Low-rank adaptation updates small trainable weight matrices while keeping the base weights frozen. The product of the experiment was the step-eight LoRA weight checkpoint. The tools and submission interface served as the execution environment for the weight comparison. [LoRA paper](https://arxiv.org/abs/2106.09685)

## Submission and reward

1. **Capture the deliverable.** The training host read the model's submitted file bytes from the platform and bound them to the original trajectory and stage. On multi-stage tasks, it sealed the initial submission before delivering the follow-up. Each stage retained its own record, including when a model reused an unchanged attachment.
2. **Verify what can be computed.** Task-specific checks reopened workbooks or read structured files, recomputed values from frozen inputs, and checked formulas, units, periods and required fields. For example, a formula check could change an upstream input and test whether the downstream output moved by the expected amount. A readable workbook with a broken reference could be scored as a business error.
3. **Review claims that require interpretation.** Evidence-based rubric checks addressed issues such as whether a disclosure supported the stated inference or a revision answered the follow-up. Review findings named the criterion and pointed to evidence in the source or submission. In one staged rubric, pass, partial and fail accrued 1, 0.5 and 0 of the criterion weight. A failed critical criterion multiplied that stage's subtotal by 0.49, and the initial and follow-up stages contributed 25% and 75% respectively.
4. **Write the verified scalar.** The host recorded the reward, a separate scoring event and the completion in order, then verified the final platform state. Retries reconciled prior writes against the same receipt. A missing or unreadable platform artifact, a timeout without a score, or unresolved conflict between a deterministic check and the review left the trajectory without a business reward. This preserved the difference between a technical failure and a valid submission that earned a low score.

Two earlier attempts stopped before any optimizer update. The first stopped during reward reconciliation. The exact triggering API response is unknown. A replay verified recovery when reward components and the final scalar appeared at different times and when write confirmations were interrupted. The second stop came from rejecting an unchanged attachment reused across stages. The successful run incorporated both fixes. A suspect trajectory could be quarantined while the rest of its batch continued, provided the remaining submissions and reward writes reconciled.

## Samples that reached the optimizer

The managed run used Group Sequence Policy Optimization (GSPO). GSPO estimates advantage from relative rewards within a group. Its importance weight is computed at the sequence level. That makes the distinction between **a rollout that ran** and **a rollout that changed the weights** material. Four responses were sampled per group. A group could contribute with at least two eligible trajectories and differentiated rewards. The run excluded errors, timeouts, truncations, all-pass and all-fail groups, and zero-advantage samples as configured. [GSPO paper](https://arxiv.org/abs/2507.18071)

| Training measure | Observed or configured value |
| --- | ---: |
| Tasks on the training roster | 25 |
| Trajectory attempts in the successful run | 196 |
| Trajectories consumed by the optimizer | 112 |
| Groups consumed by the optimizer | 32 |
| Distinct tasks represented in those groups | 20 |
| Completed GSPO LoRA updates | 8 |
| Nominal group size / minimum eligible trajectories | 4 / 2 |
| Groups per update | 4 |
| Learning rate | 0.000001 |
| Rollout temperature / top-p | 1.0 / 1.0 |

The 32 groups comprised four with two consumed trajectories, eight with three, and twenty with four. Counts come from the training service's optimizer admission records, reconciled with completed reward records. In total, 57.1% of attempts entered the optimizer. The group and trajectory counts measure the effective training dose. The remaining attempts also used execution capacity.

## Paired evaluation

The comparison ran the base configuration and the final step-eight adapter on the same 18 frozen tasks, with one rollout per arm per task. The task instructions, source file bytes, tool interfaces, inference settings and execution limits were matched. Twelve tasks came from earlier internal research material held out of this run, and six came from **SpreadsheetBench 2 Verified**, split evenly between financial modeling and formula debugging. Scoring materials were inaccessible to the model in both arms.

Both managed evaluation jobs returned a top-level failure status with a generic error. All 36 underlying trajectories reached normal environment completion and yielded archived submissions. The results below come from independent review of those submissions, with local recalculation of the workbooks. The platform's aggregate score is outside this analysis.

The independent reviewers were **two model reviewers**, identified here as Reviewer 1 and Reviewer 2. Each reviewed anonymized submissions and supporting evidence, worked without the other reviewer's ballot, and locked a case-level vote and usability decision before the model identity was revealed. Votes prioritized the decision, calculations and evidentiary support over differences in prose. Disagreements were checked against the original evidence. One remained unresolved. An output counted as directly usable only if both reviewers said it was.

For the external tasks, the SpreadsheetBench 2 Verified comparator checked the designated cells against the reference after workbook recalculation. The review also examined incorrect formulas and unintended edits elsewhere in the workbook. As a check on the scoring setup, all six reference outputs passed and all six unedited inputs failed. The local LibreOffice recalculation path differed from the benchmark's official path, including its handling of iterative recalculation. These results cover a six-task sample. [SpreadsheetBench 2 Verified](https://spreadsheetbench.github.io/blog/spreadsheetbench-2-verified/)

## Outcomes and representative examples

| Evaluation set | Pairs | Adapter wins | Ties | Adapter losses | Unresolved | Severe regressions | Directly usable, base | Directly usable, adapter |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Internal research material | 12 | 6 | 3 | 3 | 0 | 2 | 7/12 | 8/12 |
| External spreadsheet tasks | 6 | 3 | 1 | 1 | 1 | 1 | 0/6 | 0/6 |
| **Total** | **18** | **9** | **4** | **4** | **1** | **3** | **7/18** | **8/18** |

The three severe regressions were a subset of the four losses. A pairwise win means that one output was substantively better on that question. Professional usability required both reviewers to accept the entire deliverable. That distinction matters most on the spreadsheet tasks, where correcting more formulas could earn a win while unresolved errors still made the workbook unusable.

- **Revenue exposure versus profit impact · Win.** Both arms calculated the same exposure from commissions and advertising. The base output put an assumed fulfillment cost saving and an advertising contribution margin adjustment into its reported revenue impact. The adapter reported the revenue exposure and kept fulfillment savings separate as an unverified assumption.
- **Diluted EPS denominator · Win.** Both workbooks computed the same diluted EPS. The base output's written explanation reversed the direction of the denominator error. The adapter correctly explained that using the larger share count understated EPS. Both reviewers still rated both workbooks usable.
- **First-year software economics · Severe regression.** For one option, US$300,000 of modeled savings minus US$150,000 in annual costs and US$120,000 in implementation costs leaves US$30,000 in first-year net benefit. The adapter reported a US$70,000 loss even though its own payback calculation implied recovery inside a year. Both reviewers preferred the base output.

## Limits and released material

Each pair represents one draw per arm. The sample is too small to establish a stable effect size or regression rate. The internal tasks were held out of this run but came from earlier project material. The external subset samples one benchmark, whose public materials may have appeared in the base model's training. These model-reviewed results measure performance on research deliverables. Investment returns and stock selection were outside the experiment's scope.

The documented platform charges posted on December 10 totaled **US$224.01**. This comprised US$198.56 for the successful training run, US$1.22 for two earlier zero-update attempts and US$24.23 for the paired evaluation. The training charges were still pending final settlement at readback. This accounting covers the listed platform runs and excludes time spent constructing, reviewing and operating the experiment.

The public dataset contains six short synthetic training tasks and a runnable two-stage research workflow. The longer example reconstructs the mechanism of a task whose trajectories contributed an optimizer update. It uses newly written inputs and includes a draft seal, staged evidence, executable scoring and authored tool replays. The historical results above come from the managed run. Reproducing the aggregates would require the frozen historical inputs, scoring materials, archived outputs and managed model configuration. [Public RL dataset](dataset/README.md)

## Acknowledgment

Thank you to the Trajectory team for the managed infrastructure and trial credits that supported this experiment. Feedback from the Mind Lab and Fireworks AI teams on reward design and evaluation for tool-using research models is welcome. [Trajectory](https://www.trajectory.ai/) · [Mind Lab](https://www.mindlab.im/) · [Fireworks AI](https://fireworks.ai/)
