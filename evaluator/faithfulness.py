# evaluator/faithfulness.py

def evaluate_faithfulness(response: str, reference: str) -> float:
    return 1.0 if response.strip().lower() == reference.strip().lower() else 0.5
