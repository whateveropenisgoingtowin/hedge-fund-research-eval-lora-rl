#!/usr/bin/env python3
"""Load synthetic tasks and grade structured submissions with the Python standard library."""

import argparse
import json
import re
import sys
from decimal import Decimal, DecimalException, localcontext
from itertools import combinations, product
from operator import add, mul, sub, truediv
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CASE_ID = re.compile(r"HFRE-[0-9]{3}")
MAX_JSON_BYTES = 128_000
TOLERANCE = Decimal("0.000001")
OPERATIONS = {"+": add, "-": sub, "*": mul, "/": truediv, "min": min, "max": max}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Repeated JSON key: {key}")
        result[key] = value
    return result


def parse_document(path):
    with path.open("rb") as stream:
        document = stream.read(MAX_JSON_BYTES + 1)
    if len(document) > MAX_JSON_BYTES:
        raise ValueError("JSON document exceeds 128 kB")
    result = json.loads(document.decode("utf-8"), object_pairs_hook=unique_object)
    if not isinstance(result, dict):
        raise ValueError("Expected a JSON object")
    return result


def load_case(case_id, *, judge=False):
    if CASE_ID.fullmatch(case_id) is None:
        raise ValueError("Expected a case ID such as HFRE-001")
    partition = "judge" if judge else "learner"
    return parse_document(ROOT / partition / "cases" / f"{case_id}.json")


def decimal_string(value):
    if not isinstance(value, str) or len(value) > 64:
        raise ValueError("Expected a decimal string")
    result = Decimal(value)
    if not result.is_finite() or result.copy_abs() > Decimal("1e40"):
        raise ValueError("Expected a finite number within the supported range")
    return result


def compile_expression(expression, dependencies, *, depth=0):
    """Compile the small JSON arithmetic language without evaluating arbitrary code."""
    if depth > 16:
        raise ValueError("Expression is too deeply nested")
    if type(expression) is int and -1000 <= expression <= 1000:
        constant = Decimal(expression)
        return lambda values: constant
    if isinstance(expression, str) and expression in dependencies:
        return lambda values: values[expression]
    if not isinstance(expression, list) or len(expression) != 3:
        raise ValueError("Expected an evidence ID, small integer or [operator, left, right]")

    operation, left, right = expression
    if not isinstance(operation, str) or operation not in OPERATIONS:
        raise ValueError("Unsupported arithmetic operator")
    evaluate_left = compile_expression(left, dependencies, depth=depth + 1)
    evaluate_right = compile_expression(right, dependencies, depth=depth + 1)
    apply_operation = OPERATIONS[operation]
    return lambda values: apply_operation(evaluate_left(values), evaluate_right(values))


def references(expression):
    if isinstance(expression, list):
        return references(expression[1]) | references(expression[2])
    if isinstance(expression, str):
        return {expression}
    return set()


def source_probes(source_values, expected_sources):
    """Vary required facts, including on both sides of common caps and floors."""
    for source in sorted(expected_sources):
        value = source_values[source]
        for updated in (Decimal(0), value / 2, value * 2, value + 1):
            if updated != value:
                yield {**source_values, source: updated}
    for first, second in combinations(sorted(expected_sources), 2):
        for first_scale, second_scale in product((Decimal("0.5"), 2), repeat=2):
            yield {
                **source_values,
                first: source_values[first] * first_scale,
                second: source_values[second] * second_scale,
            }


def matching_strings(actual, expected):
    return (
        isinstance(actual, list)
        and all(isinstance(item, str) for item in actual)
        and len(actual) == len(expected)
        and set(actual) == set(expected)
    )


def metric_checks(metric, required, source_values):
    checks = {
        "unit": False,
        "value": False,
        "evidence": False,
        "formula_sources": False,
        "formula_recalculation": False,
    }
    if not isinstance(metric, dict) or set(metric) != {"unit", "value", "evidence", "expr"}:
        return checks

    expected_expression = required["expr"]
    expected_sources = references(expected_expression)
    expected_formula = compile_expression(expected_expression, source_values)
    expected_value = expected_formula(source_values)
    checks["unit"] = metric["unit"] == required["unit"]
    checks["evidence"] = matching_strings(metric["evidence"], expected_sources)
    try:
        checks["value"] = abs(decimal_string(metric["value"]) - expected_value) <= TOLERANCE
    except (ValueError, DecimalException):
        pass

    try:
        actual_formula = compile_expression(metric["expr"], source_values)
        checks["formula_sources"] = references(metric["expr"]) == expected_sources
        if abs(actual_formula(source_values) - expected_value) > TOLERANCE:
            return checks
        for probe in source_probes(source_values, expected_sources):
            try:
                probe_value = expected_formula(probe)
            except DecimalException:
                continue
            if abs(actual_formula(probe) - probe_value) > TOLERANCE:
                return checks
        checks["formula_recalculation"] = True
    except (ValueError, DecimalException):
        pass
    return checks


def score(task, rubric, submission):
    """Assign 1 only when all required artifact and decision checks pass."""
    source_values = {key: decimal_string(fact["value"]) for key, fact in task["facts"].items()}
    metrics = submission.get("metrics")
    memo = submission.get("memo")
    reported_metrics = metrics if isinstance(metrics, dict) else {}
    reported_memo = memo if isinstance(memo, dict) else {}
    with localcontext() as context:
        context.prec = 40
        metric_results = {
            key: metric_checks(reported_metrics.get(key), required, source_values)
            for key, required in rubric["metrics"].items()
        }
    memo_results = {
        "decision": reported_memo.get("decision") == rubric["memo"]["decision"],
        "basis": matching_strings(reported_memo.get("basis"), rubric["memo"]["basis"]),
        "unresolved": matching_strings(reported_memo.get("unresolved"), rubric["memo"]["unresolved"]),
    }
    exact_schema = (
        set(submission) == {"metrics", "memo"}
        and set(reported_metrics) == set(rubric["metrics"])
        and set(reported_memo) == {"decision", "basis", "unresolved"}
    )
    usable = exact_schema and all(all(checks.values()) for checks in metric_results.values())
    usable = usable and all(memo_results.values())
    return {
        "case_id": task["case_id"],
        "status": "scored",
        "reward": int(usable),
        "checks": {"schema": exact_schema, "metrics": metric_results, "memo": memo_results},
    }


def grade_file(task, rubric, submission_path):
    try:
        submission = parse_document(submission_path)
    except FileNotFoundError:
        return {"case_id": task["case_id"], "status": "no_submission", "reward": None}
    except (ValueError, RecursionError):
        return {"case_id": task["case_id"], "status": "invalid_submission", "reward": 0}
    return score(task, rubric, submission)


def replay(task, judge):
    return {
        "case_id": task["case_id"],
        "reference": score(task, judge["rubric"], judge["reference"]),
        "constructed_negative": score(task, judge["rubric"], judge["negative"]["submission"]),
    }


def emit(document):
    print(json.dumps(document, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List learner case IDs and titles")
    for command in ("observe", "read", "grade", "replay"):
        subparser = commands.add_parser(command)
        subparser.add_argument("case_id")
        if command == "read":
            subparser.add_argument("fact_id")
        if command == "grade":
            subparser.add_argument("submission", type=Path)
    args = parser.parse_args()

    try:
        if args.command == "list":
            task_paths = sorted((ROOT / "learner" / "cases").glob("HFRE-*.json"))
            tasks = (parse_document(path) for path in task_paths)
            emit([{"case_id": task["case_id"], "title": task["title"]} for task in tasks])
            return 0

        task = load_case(args.case_id)
        if args.command == "observe":
            fact_index = {
                key: {"unit": fact["unit"], "description": fact["description"]}
                for key, fact in task["facts"].items()
            }
            emit({**task, "facts": fact_index})
            return 0
        if args.command == "read":
            emit({"fact_id": args.fact_id, **task["facts"][args.fact_id]})
            return 0

        judge = load_case(args.case_id, judge=True)
        if args.command == "grade":
            emit(grade_file(task, judge["rubric"], args.submission))
        if args.command == "replay":
            emit(replay(task, judge))
        return 0
    except (OSError, ValueError, KeyError) as error:
        print(f"Hedge Fund Research Eval: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
