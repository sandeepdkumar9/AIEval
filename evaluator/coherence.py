# evaluator/coherence.py

import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk import pos_tag

#nltk.download('punkt', quiet=True)
#nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.data.path.append('./nltk_data')

def evaluate_coherence(response: str) -> float:
    sentences = sent_tokenize(response)

    if not sentences:
        return 0.0

    coherent_sentences = 0

    for sentence in sentences:
        tokens = word_tokenize(sentence)
        tags = pos_tag(tokens)

        has_noun = any(tag.startswith("NN") for _, tag in tags)
        has_verb = any(tag.startswith("VB") for _, tag in tags)

        if has_noun and has_verb:
            coherent_sentences += 1

    coherence_score = coherent_sentences / len(sentences)
    return round(coherence_score, 2)
