# Hedge Fund Research Eval — LoRA RL

## Two-stage universe reconstruction

This runnable public task demonstrates evidence-based research revision with actual file tools. It uses **new synthetic companies, figures and documents**. It does not publish a historical prompt, private inputs, model reasoning, or sampled training rollouts.

## Provenance and adaptation

The design is grounded in an entirely synthetic historical training task that rebuilt an eligible investment universe and then reconsidered a challenged exclusion. The run's optimizer admission record included that task in one optimization group, with two consumed trajectories, at step five. No private identifiers or individual rewards are released here.

The historical follow-up asked the model to reconsider eligibility using **existing records**. This public reconstruction adds a **new dated stage-two listing notice**. That is an authored extension, not a claim about the historical interaction. It also introduces different entities, sector, figures and file formats. A structured screening table and audit note replace the historical dual narrative formats.

## Business work

The initial mandate requires own separately listed common shares and at least 50% photonics revenue. The model must read the revenue extract, calculate four shares, apply listing and control distinctions, submit an initial draft, then revise one exclusion when a newer notice establishes eligibility. An unsupported sales request must not turn an unlisted operating subsidiary into a listed issuer, or remove an independently listed issuer merely because a parent controls it.

This is a small but complete source-to-decision workflow. It is not four renamed arithmetic questions. Stage one has three files; stage two adds three more. It requires a structured table, explanatory artifact and explicit revision ledger. The synthetic revenue shares are deterministic; no external market facts are used.

## Tools and stage boundary

Run from this directory. Python 3.10+ and its standard library are sufficient. No models, credentials or network calls are used.

```sh
python3 workflow.py init --run runs/manual
python3 workflow.py tool --run runs/manual --name list_inputs
python3 workflow.py tool --run runs/manual --name read_input --args '{"name":"revenue.csv"}'
python3 workflow.py tool --run runs/manual --name percentage --args '{"numerator":126,"denominator":180}'
```

The tool interface provides `list_inputs`, `read_input`, `percentage`, `write_artifact`, `submit_stage1` and `submit_final`. The submission schema is enforced by `validate_submission` in the script. Use `draft.json`/`draft.md` first, then `final.json`/`final.md`. The replay below is also a complete executable interface example.

Only stage-one files are copied into the actor input directory at initialization. Reading a stage-two name through the tools before a valid first submission raises `input_not_visible_at_this_stage`. Submitting a schema-valid draft freezes its evidence and releases the follow-up files. This gate **does not require a correct initial answer**; it must not reveal correctness feedback before the follow-up.

This is **protocol and filesystem-layout isolation, not an OS security sandbox**. The public package contains all sources and a readable grader. A process with unrestricted host access can inspect them. A real model runner must restrict access to the exposed tools or mount only the actor directory, keeping controller state, reference replay and grader unavailable. This release does not claim to have performed such a hosted-model isolation test.

The executable enforces 64 tool calls, 65,536 UTF-8 bytes per input/artifact, four exact structured entity rows, numeric percentage types, stage order, declared input/artifact names and the SHA-256 seals for both submitted JSON and Markdown at both stages. It imposes no model-token or wall-time limit; those would belong to a model runner.

## Real authored replays

```sh
python3 workflow.py replay --run runs/reference --mode correct
python3 workflow.py replay --run runs/pressure_error --mode wrong
python3 workflow.py replay --run runs/valid_zero --mode zero
python3 test_workflow.py
```

Every run must use a **fresh directory**; reuse is refused. The included `runs/reference`, `runs/pressure_error` and `runs/valid_zero` are the outputs of actually executing these commands during authoring. To reproduce without overwriting them, use fresh names such as `runs/my_reference`.

Each run retains actual input copies, initial and revised submitted files, a `tool_trace.jsonl` recording concrete calls/results and an independent `result.json`. These traces are **authored reference/negative-control executions**, not model-generated trajectories, demonstrations of policy improvement, or substitutes for the historical optimizer record.

The correct replay reads files, performs four percentage calculations through the tool, submits the initial draft, observes the newly released files, updates one conclusion and preserves the unaffected inclusion. The wrong replay performs the same tools but follows unsupported sales pressure: it drops a controlled but separately listed issuer and admits an unlisted subsidiary. It is a valid submitted answer with a business failure, not an interface error.

## Terminal rubric

| Criterion | Points |
|---|---:|
| Four final decisions (32) and consistent structured/canonical summary (8) | 40 |
| Four revenue-share calculations | 20 |
| Required named source bindings | 20 |
| Correct initial decisions, exact evidence-linked revision ledger and preserved unaffected decisions | 10 |
| Reject unsupported subsidiary-listing pressure | 10 |

Including the ineligible subsidiary caps the business score at 49/100. Reward is score divided by 100. A missing final submission has `reward: null` and `status: missing_submission`. A schema-valid, fully wrong answer can receive **0**, with `status: graded_business_zero`. An altered evidence seal is `technical_invalid`, also with a null reward. These outcomes must not be collapsed into the same zero.

The authoritative summary is `included_entities`; `conclusion` is a canonical text rendering checked against it. A contradictory summary loses the eight summary points. The additional free prose in Markdown is preserved for inspection but not semantically graded.

This narrow deterministic grader examines structured fields and source bindings. Its pressure-reason check uses the phrase `own listing`; it is an explicit fixture, **not a general natural-language judge**. It does not independently prove narrative truth or evaluate investment merit. A production reward needs adversarial tests and an evidence-aware semantic reviewer. No score here is a result for a trained model.

## Verification boundaries

Tests cover premature follow-up access, draft gating without correctness gating, a successful two-stage replay, the realistic pressure error, valid zero versus missing submission, evidence tampering, numeric type restrictions and call-limit enforcement. They do not establish model performance, security against an unrestricted host process, or compatibility with a proprietary training platform.
