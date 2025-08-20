# evaluator/relevance.py

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

#nltk.download('punkt', quiet=True)
#nltk.download('stopwords', quiet=True)
nltk.data.path.append('./nltk_data')
def evaluate_relevance(response: str, question: str) -> float:
    stop_words = set(stopwords.words('english'))

    response_tokens = set(word_tokenize(response.lower()))
    question_tokens = set(word_tokenize(question.lower()))

    # Remove stopwords
    response_keywords = response_tokens - stop_words
    question_keywords = question_tokens - stop_words

    # Jaccard similarity
    intersection = response_keywords & question_keywords
    union = response_keywords | question_keywords

    if not union:
        return 0.0

    relevance_score = len(intersection) / len(union)
    return round(relevance_score, 2)
