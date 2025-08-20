# main.py

from framework.test_engine import run_tests
import json

if __name__ == "__main__":
    results = run_tests("dataset/sample_data.json")
    print(json.dumps(results, indent=2))
