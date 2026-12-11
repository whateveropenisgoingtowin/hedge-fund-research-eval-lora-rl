# Hedge Fund Research Eval — LoRA RL · Synthetic research tasks

Six newly written financial and operational research tasks have a local tool, executable reward, reference submissions, and constructed business-error controls. Each case uses fictional organizations, figures, and decisions. The task files mark their provenance as `reconstructed_synthetic`.

The [two-stage investment-universe workflow](workflow/README.md) is a seventh training environment. It reconstructs a workflow that contributed an optimization group in the reported run. The public version uses newly written inputs and shows actual local tool calls, a sealed draft, a follow-up and three authored reward replays.

| Task | Decision checked | Constructed business error |
| --- | --- | --- |
| HFRE-001 · Inventory impairment | Apply the impairment test to each lot | Offset one lot's loss with expected profit on a different lot |
| HFRE-002 · Foreign-currency payable | Price the hedged and unhedged notionals and add a fee once | Price the entire payable at spot |
| HFRE-003 · Warranty reserve | Estimate the claim rate from a completed observation window | Count immature observations as fully observed |
| HFRE-004 · Lease escalation | Apply a contractual floor and cap to annual index growth | Ignore the cap and exceed the stated authority |
| HFRE-005 · Generation availability | Weight operating windows by eligible hours | Average window percentages with equal weights |
| HFRE-006 · Randomized conversion | Preserve the randomized denominator | Use a post-assignment group as the treatment denominator |

## Run locally

Python 3.10 or later is sufficient. The commands use local files and the standard library.

```sh
cd dataset
python3 hfre.py list
python3 hfre.py observe HFRE-004
python3 hfre.py read HFRE-004 new_index
python3 hfre.py grade HFRE-004 submission.json
python3 hfre.py replay HFRE-004
python3 -B -m unittest -v
```

`observe` returns the commission, deliverable, and evidence index. `read` returns the value of one indexed fact. `grade` evaluates a structured submission. `replay` runs both authored controls and emits their grading diagnostics.

## Submission

Use the metric IDs, units, and decision options in the task's `deliverable`. Submit a JSON object with this shape. The identifiers below illustrate the format.

```json
{
  "metrics": {
    "eligible_amount": {
      "value": "17.25",
      "unit": "USD",
      "expr": ["-", "gross_amount", "ineligible_amount"],
      "evidence": ["gross_amount", "ineligible_amount"]
    }
  },
  "memo": {
    "decision": "QUALIFIES",
    "basis": ["gross_amount", "ineligible_amount", "approval_threshold"],
    "unresolved": ["secondary_condition"]
  }
}
```

`expr` accepts an evidence ID, an integer from −1,000 to 1,000, or a binary expression `[operator, left, right]`. Supported operators are `+`, `-`, `*`, `/`, `min`, and `max`. List the fact IDs that appear in the expression in `evidence`. Decimal results use strings. A rate of 8% is reported as `"8"` with unit `pct`. The memo is a structured outcome with the evidence needed for the decision and the relevant unknowns.

## Reward and runtime access

The evaluator computes reference values from the task facts with decimal arithmetic. It verifies the submitted value within an absolute tolerance of 0.000001 in the stated unit. It also checks the formula's source IDs and evaluates the formula on changed inputs to catch hardcoded values and common incorrect dependencies. The finite probes check agreement on sampled inputs.

Reward is **1** when the schema, calculations, evidence, decision, and treatment of unknowns all pass. A submitted business error or invalid JSON earns **0**. A missing submission returns `no_submission` and `reward: null`. An evaluator I/O or configuration error exits separately so a runner can handle it as a technical fault. For training, collect read-only tool observations and the final submission, then write the evaluator's terminal reward to that same rollout. The examples provide authored control submissions for testing the reward.

Run `observe` and `read` in the learner environment. Mount only `learner/` and `hfre.py` there, or broker those two commands. Keep `judge/`, `grade`, and `replay` in the evaluator process. Pass just the submission artifact across that boundary. The public repository includes the judge fixtures so other researchers can reproduce the checks. Any model with read access to the complete checkout can see those fixtures.

## Provenance and scope

The six prompts, fact tables, decisions, rubrics, and positive and negative submissions were authored for this release. Accounting and research conventions inform the scenarios. Every numeric input, evidence description, and fixture submission is synthetic and was written for these fictional cases.

Every case belongs to the public demonstration and training set. The reward covers arithmetic, evidence binding, and the specified structured decision. Use independently sourced, separately sealed tasks to evaluate prose quality and task-family generalization after training.
