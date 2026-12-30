from benchmark.run_benchmark import evaluate

def test_recommendation_acceptance_benchmark():
    results = evaluate()
    failed = [r for r in results if not r["passed"]]
    assert not failed, failed
