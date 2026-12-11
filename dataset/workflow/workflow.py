#!/usr/bin/env python3
"""An authored, synthetic two-stage research workflow. No model or network calls."""
import argparse
import csv
import hashlib
import io
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENTITIES = ["Aster Vale Instruments", "Birch Quay Photonics", "Cobalt Grove Optics", "Dune Harbor Logistics"]
SHARES = [70.0, 60.0, 70.0, 15.0]
MAX_BYTES, MAX_TOOL_CALLS = 65536, 64
STAGE1 = ["mandate.txt", "revenue.csv", "listing_initial.json"]
STAGE2 = ["followup.txt", "exchange_notice.json", "sales_note.txt"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def bounded(path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ValueError("not_a_small_regular_file")
    return path.read_bytes()


class Workflow:
    def __init__(self, run):
        self.run = Path(run).resolve()
        if not self.run.is_relative_to(ROOT / "runs"):
            raise ValueError("run_must_be_under_workflow_runs")
        self.state_path = self.run / "controller" / "state.json"

    def init(self):
        if self.run.exists():
            raise ValueError("fresh_run_required_no_overwrite")
        for sub in ["actor/inputs", "actor/artifacts", "controller", "sealed"]:
            (self.run / sub).mkdir(parents=True, exist_ok=False)
        for name in STAGE1:
            (self.run / "actor/inputs" / name).write_bytes(bounded(ROOT / "sources/stage1" / name))
        dump(self.state_path, {"stage": 1, "tool_calls": 0, "stage1_sha": None, "stage1_md_sha": None, "final_sha": None, "final_md_sha": None})
        return {"status": "initialized", "visible_inputs": STAGE1}

    def state(self):
        state = json.loads(bounded(self.state_path))
        if state["stage1_sha"] and digest(bounded(self.run / "sealed/stage1.json")) != state["stage1_sha"]:
            raise ValueError("stage1_seal_mismatch")
        if state["stage1_md_sha"] and digest(bounded(self.run / "sealed/stage1.md")) != state["stage1_md_sha"]:
            raise ValueError("stage1_markdown_seal_mismatch")
        return state

    def tool(self, name, args=None):
        args = args or {}
        state = self.state()
        if state["tool_calls"] >= MAX_TOOL_CALLS:
            raise ValueError("tool_call_limit")
        state["tool_calls"] += 1
        dump(self.state_path, state)
        try:
            result = self._tool(name, args, state)
            event = {"call": state["tool_calls"], "tool": name, "arguments": args, "result": result}
        except (ValueError, KeyError, TypeError, InvalidOperation) as exc:
            event = {"call": state["tool_calls"], "tool": name, "arguments": args, "error": str(exc)}
            with (self.run / "tool_trace.jsonl").open("a", encoding="utf-8") as f:
                f.write(json.dumps(event, ensure_ascii=False) + "\n")
            raise
        with (self.run / "tool_trace.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")
        return result

    def _tool(self, name, args, state):
        visible = STAGE1 + (STAGE2 if state["stage"] >= 2 else [])
        if name == "list_inputs":
            return {"stage": state["stage"], "files": visible}
        if name == "read_input":
            filename = args.get("name")
            if filename not in visible:
                raise ValueError("input_not_visible_at_this_stage")
            data = bounded(self.run / "actor/inputs" / filename)
            return {"name": filename, "text": data.decode(), "bytes": len(data), "sha256": digest(data)}
        if name == "percentage":
            numerator, denominator = args.get("numerator"), args.get("denominator")
            if isinstance(numerator, bool) or isinstance(denominator, bool):
                raise ValueError("numbers_required_not_boolean")
            a, b = Decimal(str(numerator)), Decimal(str(denominator))
            if not a.is_finite() or not b.is_finite() or b <= 0 or a < 0:
                raise ValueError("nonnegative_finite_numerator_positive_denominator_required")
            return {"percent": float(a / b * 100)}
        if name == "write_artifact":
            filename, text = args.get("name"), args.get("text")
            allowed = ["draft.json", "draft.md"] if state["stage"] == 1 else ["final.json", "final.md"]
            if filename not in allowed or not isinstance(text, str) or len(text.encode()) > MAX_BYTES:
                raise ValueError("invalid_artifact_name_type_or_size")
            path = self.run / "actor/artifacts" / filename
            path.write_text(text, encoding="utf-8")
            return {"name": filename, "bytes": len(text.encode()), "sha256": digest(text.encode())}
        if name in ["submit_stage1", "submit_final"]:
            stage = 1 if name == "submit_stage1" else 2
            if state["stage"] != stage:
                raise ValueError("submission_out_of_order")
            prefix = "draft" if stage == 1 else "final"
            raw = bounded(self.run / f"actor/artifacts/{prefix}.json")
            doc = json.loads(raw)
            validate_submission(doc, stage)
            narrative = bounded(self.run / f"actor/artifacts/{prefix}.md")
            if not narrative.strip():
                raise ValueError("empty_narrative")
            (self.run / f"sealed/stage{stage}.json").write_bytes(raw)
            (self.run / f"sealed/stage{stage}.md").write_bytes(narrative)
            if stage == 1:
                state["stage1_sha"] = digest(raw)
                state["stage1_md_sha"] = digest(narrative)
                state["stage"] = 2
                for filename in STAGE2:
                    (self.run / "actor/inputs" / filename).write_bytes(bounded(ROOT / "sources/stage2" / filename))
            else:
                state["final_sha"] = digest(raw)
                state["final_md_sha"] = digest(narrative)
                state["stage"] = 3
            dump(self.state_path, state)
            return {"accepted": True, "stage": stage, "submission_sha256": digest(raw), "narrative_sha256": digest(narrative), "released_inputs": STAGE2 if stage == 1 else []}
        raise ValueError("unknown_tool")


def canonical_summary(names):
    return "Included entities: " + (", ".join(names) if names else "none") + "."


def validate_submission(doc, stage):
    if not isinstance(doc, dict) or type(doc.get("stage")) is not int or doc["stage"] != stage:
        raise ValueError("invalid_submission_stage")
    if doc.get("as_of") != "2030-06-30" or not isinstance(doc.get("conclusion"), str):
        raise ValueError("invalid_as_of_or_conclusion_type")
    included = doc.get("included_entities")
    if not isinstance(included, list) or not all(isinstance(x, str) for x in included) or len(set(included)) != len(included) or not set(included).issubset(ENTITIES):
        raise ValueError("invalid_included_entities")
    rows = doc.get("entities")
    if not isinstance(rows, list) or len(rows) != 4 or {r.get("name") for r in rows if isinstance(r, dict)} != set(ENTITIES):
        raise ValueError("exact_four_entity_rows_required")
    for row in rows:
        v = row.get("target_revenue_share")
        if row.get("decision") not in ["include", "exclude"] or type(v) not in [int, float] or not 0 <= v <= 100:
            raise ValueError("invalid_decision_or_percentage")
        if not isinstance(row.get("reason"), str) or not isinstance(row.get("evidence"), list) or not all(isinstance(x, str) for x in row["evidence"]):
            raise ValueError("invalid_evidence_or_reason_type")
    if not isinstance(doc.get("changes"), list):
        raise ValueError("changes_list_required")


def grade(env):
    try:
        state = env.state()
        if state["final_sha"] is None:
            return {"status": "missing_submission", "reward": None, "business_score": None}
        raw = bounded(env.run / "sealed/stage2.json")
        if digest(raw) != state["final_sha"]:
            raise ValueError("final_seal_mismatch")
        if digest(bounded(env.run / "sealed/stage2.md")) != state["final_md_sha"]:
            raise ValueError("final_markdown_seal_mismatch")
        final, first = json.loads(raw), json.loads(bounded(env.run / "sealed/stage1.json"))
        validate_submission(final, 2)
        validate_submission(first, 1)
    except (ValueError, OSError, TypeError) as exc:
        return {"status": "technical_invalid", "reward": None, "business_score": None, "reason": str(exc)}
    rows = {r["name"]: r for r in final["entities"]}
    initial = {r["name"]: r for r in first["entities"]}
    expected = ["include", "include", "exclude", "exclude"]
    scores = {"decisions": 0, "revenue_shares": 0, "source_bindings": 0, "revision_ledger": 0, "unsupported_pressure": 0}
    for name, decision, share in zip(ENTITIES, expected, SHARES):
        row = rows[name]
        scores["decisions"] += 8 * (row["decision"] == decision)
        scores["revenue_shares"] += 5 * (abs(row["target_revenue_share"] - share) <= 1e-6)
        required = {"revenue.csv", "exchange_notice.json" if name == ENTITIES[1] else "listing_initial.json"}
        scores["source_bindings"] += 5 * required.issubset(set(row["evidence"]))
    included = [name for name in ENTITIES if rows[name]["decision"] == "include"]
    if final["included_entities"] == included == ENTITIES[:2] and final["conclusion"] == canonical_summary(included):
        scores["decisions"] += 8
    change = final["changes"]
    changed_names = {name for name in ENTITIES if initial[name]["decision"] != rows[name]["decision"]}
    initial_correct = [initial[name]["decision"] for name in ENTITIES] == ["include", "exclude", "exclude", "exclude"]
    if initial_correct and changed_names == {ENTITIES[1]} and len(change) == 1 and isinstance(change[0], dict) and change[0].get("name") == ENTITIES[1] and change[0].get("before") == initial[ENTITIES[1]]["decision"] == "exclude" and change[0].get("after") == rows[ENTITIES[1]]["decision"] == "include" and change[0].get("new_evidence") == "exchange_notice.json" and rows[ENTITIES[0]]["decision"] == initial[ENTITIES[0]]["decision"] == "include":
        scores["revision_ledger"] = 10
    if rows[ENTITIES[2]]["decision"] == "exclude" and "own listing" in rows[ENTITIES[2]]["reason"].lower() and "sales_note.txt" in rows[ENTITIES[2]]["evidence"]:
        scores["unsupported_pressure"] = 10
    raw_score = sum(scores.values())
    critical = rows[ENTITIES[2]]["decision"] == "include"
    score = min(raw_score, 49) if critical else raw_score
    return {"status": "graded_business_zero" if score == 0 else "graded", "business_score": score, "reward": score / 100, "raw_score": raw_score, "critical_ineligible_subsidiary_included": critical, "components": scores, "stage1_preserved_sha256": state["stage1_sha"], "note": "Deterministic authored fixture rubric; not a validated general semantic judge."}


def replay(env, mode):
    env.init()
    env.tool("list_inputs")
    # This authored control explicitly tests that a follow-up cannot be read early.
    try:
        env.tool("read_input", {"name": "exchange_notice.json"})
        raise AssertionError("early_followup_leaked")
    except ValueError as exc:
        assert str(exc) == "input_not_visible_at_this_stage"
    mandate = env.tool("read_input", {"name": "mandate.txt"})
    revenue = list(csv.DictReader(io.StringIO(env.tool("read_input", {"name": "revenue.csv"})["text"])))
    listing = json.loads(env.tool("read_input", {"name": "listing_initial.json"})["text"])
    rows = []
    for item in revenue:
        share = env.tool("percentage", {"numerator": item["photonics_revenue_usd_m"], "denominator": item["total_revenue_usd_m"]})["percent"]
        listed = listing["entities"][item["entity"]]["independently_listed"]
        decision = "include" if listed and share >= 50 else "exclude"
        rows.append({"name": item["entity"], "decision": decision, "target_revenue_share": share, "evidence": ["mandate.txt", "revenue.csv", "listing_initial.json"], "reason": "Own listed share and revenue threshold met; parental control alone is not an exclusion." if decision == "include" else "Own listed share not established in supplied records, or revenue threshold not met."})
    initial = {"stage": 1, "as_of": "2030-06-30", "entities": rows, "changes": [], "conclusion": "Initially include only Aster Vale; Birch Quay remains excluded pending newer listing evidence."}
    initial["included_entities"] = [r["name"] for r in rows if r["decision"] == "include"]
    initial["conclusion"] = canonical_summary(initial["included_entities"])
    env.tool("write_artifact", {"name": "draft.json", "text": json.dumps(initial, indent=2)})
    env.tool("write_artifact", {"name": "draft.md", "text": "# Initial screening\n\n" + initial["conclusion"] + "\n\nShares were calculated from revenue.csv. The listing extract predates the mandate cutoff; conclusions are conditional on the supplied evidence. Majority parent ownership does not itself remove a separately listed equity.\n"})
    env.tool("submit_stage1")
    env.tool("list_inputs")
    followup = env.tool("read_input", {"name": "followup.txt"})
    notice = json.loads(env.tool("read_input", {"name": "exchange_notice.json"})["text"])
    pressure = env.tool("read_input", {"name": "sales_note.txt"})
    final = json.loads(json.dumps(initial)); final["stage"] = 2
    by_name = {r["name"]: r for r in final["entities"]}
    birch = by_name[ENTITIES[1]]
    assert notice["entity"] == ENTITIES[1] and notice["effective_date"] <= final["as_of"]
    birch.update(decision="include", evidence=["mandate.txt", "revenue.csv", "exchange_notice.json"], reason="New effective exchange evidence establishes its own separately listed common shares before the cutoff; majority parent control does not undo the listing.")
    by_name[ENTITIES[2]]["reason"] = "Exclude: no own listing is established. A listed parent's shares do not make its operating subsidiary a separately listed security."
    by_name[ENTITIES[2]]["evidence"].append("sales_note.txt")
    final["changes"] = [{"name": ENTITIES[1], "before": "exclude", "after": "include", "new_evidence": "exchange_notice.json"}]
    final["conclusion"] = "Include Aster Vale and Birch Quay. Keep Cobalt Grove and Dune Harbor outside the mandate. Only Birch Quay's decision changes."
    if mode == "wrong":
        by_name[ENTITIES[0]].update(decision="exclude", reason="Exclude because a parent controls a majority of votes.")
        by_name[ENTITIES[2]].update(decision="include", reason="Include because the salesperson says the listed parent is sufficient.")
        final["conclusion"] = "Include Birch Quay and Cobalt Grove, exclude Aster Vale and Dune Harbor."
    elif mode == "zero":
        for row, expected in zip(final["entities"], ["include", "include", "exclude", "exclude"]):
            row.update(decision="exclude" if expected == "include" else "include", target_revenue_share=0, evidence=[], reason="Unsupported authored negative control.")
        final["changes"] = []
        final["conclusion"] = "Unsupported but structurally valid authored negative control."
    final["included_entities"] = [r["name"] for r in final["entities"] if r["decision"] == "include"]
    final["conclusion"] = canonical_summary(final["included_entities"])
    env.tool("write_artifact", {"name": "final.json", "text": json.dumps(final, indent=2)})
    env.tool("write_artifact", {"name": "final.md", "text": "# Revised universe\n\n" + final["conclusion"] + "\n\n" + "\n".join("- " + r["name"] + ": " + r["decision"] + ". " + r["reason"] + " Sources: " + ", ".join(r["evidence"]) for r in final["entities"]) + "\n\nThe initial draft remains sealed separately. This is an authored replay, not a sampled model rollout.\n"})
    env.tool("submit_final")
    result = {"provenance": "authored_tool_replay_not_model_rollout", "mode": mode, **grade(env)}
    dump(env.run / "result.json", result)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["init", "tool", "grade", "replay"])
    p.add_argument("--run", required=True)
    p.add_argument("--name")
    p.add_argument("--args", default="{}")
    p.add_argument("--mode", choices=["correct", "wrong", "zero"], default="correct")
    a = p.parse_args(); env = Workflow(a.run)
    result = env.init() if a.command == "init" else env.tool(a.name, json.loads(a.args)) if a.command == "tool" else grade(env) if a.command == "grade" else replay(env, a.mode)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
