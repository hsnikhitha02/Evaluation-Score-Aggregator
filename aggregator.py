# aggregator.py

from utils import normalize_score


def aggregate_scores(scores, weights):

    total_score = 0

    for metric in scores:

        score = normalize_score(scores[metric])

        weight = weights.get(metric, 0)

        total_score += score * weight

    return round(total_score, 2)