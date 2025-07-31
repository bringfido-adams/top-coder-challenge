# Model Evolution Analysis Report

This document tracks the successes and failures of different model attributes throughout the tuning process. It serves as a cumulative analysis of what works, what doesn't, and how the model's performance has evolved over various iterations.

## Model Analysis: `v3_configurable`

### 1. Attributes & Purpose
`v3_configurable` represents a critical architectural milestone in the project. It was the first model to move away from hardcoded "magic numbers" and introduce a flexible, parameter-driven design. The core logic was refactored to accept a configuration dictionary, allowing for systematic tuning of key parameters such as:

- Tiered per diem and mileage rates (`per_diem_short`, `mileage_rate_long`, etc.)
- Tiered receipt reimbursement percentages (`receipt_pct_short`, etc.)
- A minimum threshold for receipts (`receipt_min_threshold`)
- Overspending limits and penalties (`spending_limit_short`, `overspending_per_diem_multiplier`)
- Basic efficiency and sweet-spot bonuses.

The primary purpose of this model was not to achieve high accuracy immediately, but to establish the foundational framework for the iterative tuning process that would define all subsequent models.

### 2. Performance Analysis
The performance of `v3_configurable`, as documented in `experiment-log.md` and `model_performance_tracker.jsonl`, was consistently poor. 

- **Average Absolute Error:** The model's average error typically hovered between **$500 and $630**. This indicates that its predictions were, on average, very far from the expected values.
- **Match Rate:** It achieved very few exact or close matches, often below 1% for close matches and even lower for exact matches.
- **High-Error Cases:** The model struggled significantly with certain cases, consistently producing large errors (often >$1000) for the same inputs across different tuning runs. This suggests fundamental weaknesses in the logic that couldn't be solved by simple parameter tuning alone. For example, it often severely under-reimbursed for long-duration, high-mileage trips and sometimes over-reimbursed on others.

### 3. Conclusion
- **Successes:**
    - **Architectural Foundation:** Its main success was establishing the configurable model pattern. This modularity was essential for the `run_experiments.sh` script and the entire hyperparameter tuning strategy, paving the way for all future improvements.
- **Failures:**
    - **Poor Predictive Accuracy:** As a standalone solution, the model was a failure. Its parameters were not well-tuned initially, leading to extremely high error rates.
    - **Incomplete Logic:** The poor performance, even after tuning, highlighted that the underlying calculation logic was still missing key components or interactions that were present in the legacy system. It proved that simply making a flawed model configurable was not enough to solve the problem.
