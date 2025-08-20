from framework.test_engine import run_tests

def test_run():
    results = run_tests("dataset/sample_data.json")
    for result in results:
        assert 0.0 <= result['faithfulness'] <= 1.0
