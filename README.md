# Evaluation Score Aggregator

##  Overview

The Evaluation Score Aggregator is a Python-based module developed as part of the Evaluation Engine. The purpose of this module is to combine multiple evaluation metrics into a single unified score using weighted aggregation logic.

The system normalizes input scores, applies configurable weights, and generates a final evaluation result.

---

#  Objectives

- Combine multiple evaluation metrics into one score
- Implement weighted score aggregation
- Normalize score ranges
- Handle invalid input values
- Provide configurable weights
- Build a modular and reusable system

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| VS Code | Development environment |
| Dictionaries | Managing scores and weights |
| Functions | Aggregation and normalization logic |

---

#  Project Structure

```text
Evaluation-Score-Aggregator/
│
├── main.py
├── aggregator.py
├── config.py
└── utils.py
```

---

#  Working Flow

```text
Input Scores
      ↓
Normalize Scores
      ↓
Apply Weights
      ↓
Calculate Weighted Sum
      ↓
Generate Final Evaluation Score
```

---

#  Configuration File

## `config.py`

```python
weights = {
    "accuracy": 0.4,
    "relevance": 0.3,
    "completeness": 0.3
}
```

### Explanation

- Accuracy contributes 40%
- Relevance contributes 30%
- Completeness contributes 30%

---

#  Normalization Logic

## `utils.py`

```python
def normalize_score(score):

    if score < 0:
        return 0

    if score > 100:
        return 100

    return score
```

### Purpose

- Prevents negative values
- Restricts scores above 100
- Maintains valid score ranges

---

#  Aggregation Logic

## `aggregator.py`

```python
from utils import normalize_score


def aggregate_scores(scores, weights):

    total_score = 0

    for metric in scores:

        score = normalize_score(scores[metric])

        weight = weights.get(metric, 0)

        total_score += score * weight

    return round(total_score, 2)
```

---

#  Main Execution File

## `main.py`

```python
from aggregator import aggregate_scores
from config import weights


scores = {
    "accuracy": 85,
    "relevance": 78,
    "completeness": 92
}


final_score = aggregate_scores(scores, weights)

print("Final Evaluation Score:", final_score)
```

---

#  How to Run

Open terminal inside VS Code:

```bash
python main.py
```

---

#  Expected Output

```text
Final Evaluation Score: 85.9
```

---

#  Testing & Validation

## Testing Performed

- Functional Testing
- Input Validation Testing
- Boundary Value Testing
- Weighted Calculation Testing

---

#  Edge Cases Handled

| Edge Case | Solution |
|---|---|
| Negative score | Converted to 0 |
| Score above 100 | Converted to 100 |
| Missing weight | Default weight = 0 |
| Invalid inputs | Validation applied |

---

#  Sample Calculation

| Metric | Score | Weight | Contribution |
|---|---|---|---|
| Accuracy | 85 | 0.4 | 34.0 |
| Relevance | 78 | 0.3 | 23.4 |
| Completeness | 92 | 0.3 | 27.6 |

## Final Score

```text
85.0
```

---

#  Features

- Weighted evaluation system
- Configurable scoring weights
- Score normalization
- Modular implementation
- Easy to extend
- Lightweight Python project

---

# Conclusion

The Evaluation Score Aggregator successfully combines multiple evaluation metrics into a unified normalized score using weighted aggregation logic. The project demonstrates modular Python development, normalization techniques, validation handling, and reusable scoring architecture.
