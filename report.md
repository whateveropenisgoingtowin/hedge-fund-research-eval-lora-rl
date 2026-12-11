# Can hedge fund expertise become a model asset?

*Hedge Fund Research Eval — LoRA RL · December 11, 2026*

[Read in Chinese](report.zh-CN.md)

We want to turn some of the judgment behind hedge fund research into a model we can keep improving. A good analyst can tell which numbers belong in revenue, which assumptions are still unverified, and when a new document should change a conclusion.

We started with actual research commissions and the analyst feedback that changed the work. We turned those workflows into tasks with source files, tools, a required deliverable, and a reward. Then we used Trajectory to train a LoRA adapter for DeepSeek V4.1 Flash 1017. **The dataset lets you inspect six tasks from the original 21 research assignments whose training versions contributed to weight updates.** Each comes with a bilingual brief and synthetic exhibits. A separate walkthrough shows scored example submissions. [Follow one research task from brief to training](demo.html) · [Browse the six tasks](dataset/en.html)

## From a missed company to a weight update

<figure class="report-visual pipeline" aria-label="Four stages from a research brief to a LoRA update">
  <ol class="pipeline-stages">
    <li><strong>Research brief</strong><span>A broad supply-chain category hid an eligible upstream supplier.</span></li>
    <li><strong>Scored task</strong><span>Build a shortlist, revisit it after a follow-up, and cite the evidence.</span></li>
    <li><strong>Run on Trajectory</strong><span>Check the submitted files and write the reward back to the same trajectory.</span></li>
    <li><strong>Optimizer update</strong><span>The task contributed one group and two trajectories at step five.</span></li>
  </ol>
  <figcaption>Figure 1 · From an omission in real research to a verified LoRA update. <a href="demo.html">Walk through the task</a></figcaption>
</figure>

**The research brief.** In an actual supply-chain screen, an eligible upstream supplier never reached the review list. The initial draft grouped the sector too broadly and hid the component the supplier made. The review went back to the underlying supply constraints, broke the broad categories into specific components, and rebuilt the shortlist.

**The RL task.** For the historical training case, we used fictional companies and source records to recreate that review problem. The model had to deliver a first shortlist and then revisit it on follow-up. The reward checked which entities belonged in the list, what evidence supported them, and whether the revision preserved valid calls. In the public version, a second-stage listing notice makes the evidence change easy to see. You can compare two submitted answers that use the same calculations and receive different rewards because they make different listing decisions.

**The training.** We registered the historical tasks on Trajectory, checked the submitted work, and wrote the reward back to the trajectory that produced it. The shortlist case contributed **one optimizer group and two trajectories at update five**. Across the run, **112 trajectories in 32 groups** contributed to **eight LoRA updates**. The released page shows the public task’s authored local replays alongside the historical optimizer counts. [Open the walkthrough and training evidence](demo.html#training)

We followed the same approach on a real assignment to merge and audit six infrastructure payback workbooks. The original merge preserved formulas but carried over a double-counted financing cost. In training, we used synthetic workbooks and checked formula preservation and financial reconciliation independently. Two groups from that task entered the optimizer. The first case tests how to build a defensible shortlist. The second tests whether the numbers describe the right economics.

## After training, we tested on held-out tasks

The shortlist and workbook audits above show what went into training. To see whether those research judgments would carry over to other assignments, we compared the step-eight checkpoint with the base model on **18 tasks held out of this training run**. The set included 12 internal research tasks and six external spreadsheet tasks. Both versions used the same source files and tools and ran each task once. Two independent model reviewers then compared the submissions blind.

<figure class="report-visual">
  <a href="assets/figures/eval.en.png"><img src="assets/figures/eval.en.png" width="1400" height="1160" loading="lazy" alt="On 18 held-out tasks, the tuned model won nine, tied four, lost four, and had one unresolved comparison. Three losses were severe. On 12 internal tasks, seven base submissions and eight tuned submissions were directly usable. Both had zero on six external tasks."></a>
  <figcaption>Figure 2 · Paired blind results on tasks held out of this run. The top compares the two submissions. The bottom counts whole deliverables rated directly usable.</figcaption>
</figure>

On one held-out task, both models calculated **$668,800 in revenue exposure**. The base model mixed assumed cost savings into its final revenue estimate. The tuned model kept the two separate and marked the savings as unverified. Both reviewers rated the tuned deliverable usable.

On another held-out task, the tuned model turned a **$30,000 first-year benefit into a reported $70,000 loss**. Across the blind evaluation, the tuned version won 9, tied 4, lost 4 and had 1 unresolved comparison. Three losses were severe. The next test is whether the observed improvements recur on new assignments.

## Why this is possible now

Trajectory’s stated vision is for the people who know the work to define what good looks like and use that standard to improve their own models. Fireworks AI and Mind Lab are opening other paths for teams to run post-training and reinforcement learning. For us, that makes it practical to test whether a research standard can carry over from a reviewer’s comments into a model’s weights. [Trajectory’s launch](https://www.trajectory.ai/field-notes/introducing-the-trajectory-platform) · [Fireworks Training API](https://fireworks.ai/blog/training-api-general-availability) · [Mind Lab MinT](https://www.mindlab.im/zh/updates/mint-rl-infrastructure-for-experiential-intelligence)

## Explore the public tasks

The dataset starts with the full eight-sector, 24-name shortlist and its two original synthetic input files. It also includes a six-workbook cash-payback audit, a 69-issuer regional valuation audit, a screen-coverage investigation, an expert-interview revision, and a disclosure-version audit. Open a brief to see what the analyst has to deliver, then work from the attached exhibits. The guided walkthrough uses a smaller example to show staged submission and scoring. [Browse the tasks](dataset/en.html) · [Run the walkthrough locally](dataset/workflow/README.md)

We believe domain teams will increasingly keep improving models around the work they do every day. We’ll keep developing LoRA RL for financial research, test on new source packets and repeat the comparisons. The outcome we care about is whether analysts spend less time fixing conclusions, chasing source figures and rebuilding workbooks.

## Technical record

### Research tasks and training data

The model reads fixed source packets, runs tools, edits workbooks and submits the actual files. Tasks cover reconciling measures across periods, tracing formulas, and linking claims to supporting evidence. A subset adds a follow-up that asks the model to revise the initial work while preserving the parts that remain correct.

The training roster comprised 25 tasks derived from 21 source families. Nine retained a follow-up stage. The experiment started from the managed DeepSeek V4.1 Flash 1017 base configuration with no parent adapter. Low-rank adaptation updates small trainable weight matrices while keeping the base weights frozen. The product of the experiment was the step-eight LoRA weight checkpoint. The tools and submission interface served as the execution environment for the weight comparison. [LoRA paper](https://arxiv.org/abs/2106.09685)

### Submission and reward

1. **Capture the deliverable.** The training host read the model's submitted file bytes from the platform and bound them to the original trajectory and stage. On multi-stage tasks, it sealed the initial submission before delivering the follow-up. Each stage retained its own record, including when a model reused an unchanged attachment.
2. **Verify what can be computed.** Task-specific checks reopened workbooks or read structured files, recomputed values from frozen inputs, and checked formulas, units, periods and required fields. For example, a formula check could change an upstream input and test whether the downstream output moved by the expected amount. A readable workbook with a broken reference could be scored as a business error.
3. **Review claims that require interpretation.** Evidence-based rubric checks addressed issues such as whether a disclosure supported the stated inference or a revision answered the follow-up. Review findings named the criterion and pointed to evidence in the source or submission. In one staged rubric, pass, partial and fail accrued 1, 0.5 and 0 of the criterion weight. A failed critical criterion multiplied that stage's subtotal by 0.49, and the initial and follow-up stages contributed 25% and 75% respectively.
4. **Write the verified scalar.** The host recorded the reward, a separate scoring event and the completion in order, then verified the final platform state. Retries reconciled prior writes against the same receipt. A missing or unreadable platform artifact, a timeout without a score, or unresolved conflict between a deterministic check and the review left the trajectory without a business reward. This preserved the difference between a technical failure and a valid submission that earned a low score.

<figure class="report-visual platform-example">
  <a href="https://www.trajectory.ai/field-notes/whats-shipping-2026-12-07#trajectory-goes-multimodal"><img src="https://ax8atrczyjskrr9y.public.blob.vercel-storage.com/media/multimodal-screenspot-pro-sjz6yOXwnzuA1yQVNl8qCzweUuNq5K.webp" width="748" height="638" loading="lazy" alt="Trajectory’s web viewer shows the training step, attempt, tool action, pass status, and reward for a ScreenSpot-Pro task."></a>
  <figcaption>Figure 3 · The Trajectory web viewer as shown in the platform’s public ScreenSpot-Pro example. <a href="https://www.trajectory.ai/field-notes/whats-shipping-2026-12-07#trajectory-goes-multimodal">Trajectory Field Notes, December 7, 2026</a></figcaption>
</figure>

Two earlier attempts stopped before any optimizer update. The first stopped during reward reconciliation. The exact triggering API response is unknown. A replay verified recovery when reward components and the final scalar appeared at different times and when write confirmations were interrupted. The second stop came from rejecting an unchanged attachment reused across stages. The successful run incorporated both fixes. A suspect trajectory could be quarantined while the rest of its batch continued, provided the remaining submissions and reward writes reconciled.

### Samples that reached the optimizer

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

### Paired evaluation

The comparison ran the base configuration and the final step-eight adapter on the same 18 frozen tasks, with one rollout per arm per task. The task instructions, source file bytes, tool interfaces, inference settings and execution limits were matched. Twelve tasks came from earlier internal research material held out of this run, and six came from **SpreadsheetBench 2 Verified**, split evenly between financial modeling and formula debugging. Scoring materials were inaccessible to the model in both arms.

Both managed evaluation jobs returned a top-level failure status with a generic error. All 36 underlying trajectories reached normal environment completion and yielded archived submissions. The results below come from independent review of those submissions, with local recalculation of the workbooks. The platform's aggregate score is outside this analysis.

The independent reviewers were **two model reviewers**, identified here as Reviewer 1 and Reviewer 2. Each reviewed anonymized submissions and supporting evidence, worked without the other reviewer's ballot, and locked a case-level vote and usability decision before the model identity was revealed. Votes prioritized the decision, calculations and evidentiary support over differences in prose. Disagreements were checked against the original evidence. One remained unresolved. An output counted as directly usable only if both reviewers said it was.

For the external tasks, the SpreadsheetBench 2 Verified comparator checked the designated cells against the reference after workbook recalculation. The review also examined incorrect formulas and unintended edits elsewhere in the workbook. As a check on the scoring setup, all six reference outputs passed and all six unedited inputs failed. The local LibreOffice recalculation path differed from the benchmark's official path, including its handling of iterative recalculation. These results cover a six-task sample. [SpreadsheetBench 2 Verified](https://spreadsheetbench.github.io/blog/spreadsheetbench-2-verified/)

### Outcomes and representative examples

| Evaluation set | Pairs | Adapter wins | Ties | Adapter losses | Unresolved | Severe regressions | Directly usable, base | Directly usable, adapter |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Internal research material | 12 | 6 | 3 | 3 | 0 | 2 | 7/12 | 8/12 |
| External spreadsheet tasks | 6 | 3 | 1 | 1 | 1 | 1 | 0/6 | 0/6 |
| **Total** | **18** | **9** | **4** | **4** | **1** | **3** | **7/18** | **8/18** |

The three severe regressions were a subset of the four losses. A pairwise win means that one output was substantively better on that question. Professional usability required both reviewers to accept the entire deliverable. That distinction matters most on the spreadsheet tasks, where correcting more formulas could earn a win while unresolved errors still made the workbook unusable.

- **Revenue exposure versus profit impact · Win.** Both arms calculated the same exposure from commissions and advertising. The base output put an assumed fulfillment cost saving and an advertising contribution margin adjustment into its reported revenue impact. The adapter reported the revenue exposure and kept fulfillment savings separate as an unverified assumption.
- **Diluted EPS denominator · Win.** Both workbooks computed the same diluted EPS. The base output's written explanation reversed the direction of the denominator error. The adapter correctly explained that using the larger share count understated EPS. Both reviewers still rated both workbooks usable.
- **First-year software economics · Severe regression.** For one option, US$300,000 of modeled savings minus US$150,000 in annual costs and US$120,000 in implementation costs leaves US$30,000 in first-year net benefit. The adapter reported a US$70,000 loss even though its own payback calculation implied recovery inside a year. Both reviewers preferred the base output.

### Limits and cost

Each pair represents one draw per arm. The sample is too small to establish a stable effect size or regression rate. The internal tasks were held out of this run but came from earlier project material. The external subset samples one benchmark, whose public materials may have appeared in the base model's training. These model-reviewed results measure performance on research deliverables. Investment returns and stock selection were outside the experiment's scope.

The documented platform charges posted on December 10 totaled **US$224.01**. This comprised US$198.56 for the successful training run, US$1.22 for two earlier zero-update attempts and US$24.23 for the paired evaluation. The training charges were still pending final settlement at readback. This accounting covers the listed platform runs and excludes time spent constructing, reviewing and operating the experiment.

<figure class="report-visual">
  <a href="assets/figures/cost.en.png"><img src="assets/figures/cost.en.png" width="1400" height="888" loading="lazy" alt="Trajectory had posted 224.01 US dollars as of December 10, 2026, China time. Successful training cost 198.56, paired evaluation 24.23, and two zero-update attempts 1.22. Final training settlement was pending."></a>
  <figcaption>Figure 4 · Posted platform charges for the successful run, paired evaluation and two earlier zero-update attempts, as of December 10, 2026, China time.</figcaption>
</figure>

<figure class="report-visual">
  <a href="assets/figures/trajectory-billing-training.jpg"><img src="assets/figures/trajectory-billing-training.jpg" width="600" height="95" alt="Original Trajectory billing row showing US$180.84 for training and US$17.72 for sandbox usage, totaling US$198.56."></a>
  <figcaption>Figure 5 · Trajectory billing entry for the successful training run. Training compute cost US$180.84 and sandbox usage cost US$17.72, totaling US$198.56. Cropped to the run’s cost columns on December 11, 2026, China time.</figcaption>
</figure>

The public workflow reconstructs the mechanism of a task whose trajectories contributed an optimizer update. It uses newly authored synthetic inputs and includes the sealed draft, staged evidence, executable scoring and authored tool replays. Reproducing the historical results would require the frozen historical inputs, scoring materials, archived outputs and managed model configuration. [Public RL dataset](dataset/README.md)

## Acknowledgment

Thank you to the Trajectory team for the managed infrastructure and trial credits that supported this experiment. Feedback from the Mind Lab and Fireworks AI teams on reward design and evaluation for tool-using research models is welcome. [Trajectory](https://www.trajectory.ai/) · [Mind Lab](https://www.mindlab.im/) · [Fireworks AI](https://fireworks.ai/)
