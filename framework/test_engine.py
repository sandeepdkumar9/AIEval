import json
from ai_model.dummy_model import generate_response
from evaluator.faithfulness import evaluate_faithfulness
from evaluator.relevance import evaluate_relevance
from evaluator.coherence import evaluate_coherence


def run_tests(data_path: str):
    with open(data_path, 'r') as f:
        dataset = json.load(f)

    results = []

    for sample in dataset:
        prompt = sample['question']
        reference = sample['expected_answer']

        # Simulated response
        response = generate_response(prompt)

        # Metric evaluations
        faithfulness_score = evaluate_faithfulness(response, reference)
        relevance_score = evaluate_relevance(response, prompt)
        coherence_score = evaluate_coherence(response)

        results.append({
            'prompt': prompt,
            'response': response,
            'reference': reference,
            'faithfulness': faithfulness_score,
            'relevance': relevance_score,
            'coherence': coherence_score
        })

    return results
