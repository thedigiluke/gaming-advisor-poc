"""Run deterministic acceptance checks for the synthetic recommendation catalog."""
from __future__ import annotations
import json
import sys
from pathlib import Path

# Make direct execution from any working directory resolve the project package.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gaming_catalog.models import RecommendationRequest
from gaming_catalog.services import recommend_games

CASES = Path(__file__).with_name("recommendation_cases.json")

def evaluate() -> list[dict]:
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    results = []
    for case in cases:
        response = recommend_games(RecommendationRequest.model_validate(case["request"]))
        returned = {item["game_id"] for item in response["items"]}
        missing_exclusions = sorted(returned.intersection(case.get("must_exclude", [])))
        include_any = case.get("must_include_any", [])
        missing_inclusion = bool(include_any) and not returned.intersection(include_any)
        passed = not missing_exclusions and not missing_inclusion
        results.append({
            "case_id": case["case_id"],
            "description": case["description"],
            "passed": passed,
            "returned": sorted(returned),
            "violated_exclusions": missing_exclusions,
            "required_any_found": not missing_inclusion,
        })
    return results

if __name__ == "__main__":
    results = evaluate()
    print(json.dumps({"passed": sum(r["passed"] for r in results), "total": len(results), "cases": results}, indent=2))
    raise SystemExit(0 if all(r["passed"] for r in results) else 1)
