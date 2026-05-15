# main.py

from aggregator import aggregate_scores
from config import weights


scores = {
    "accuracy": 85,
    "relevance": 78,
    "completeness": 92
}


final_score = aggregate_scores(scores, weights)

print("\nFinal Evaluation Score:", final_score)