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

## Model Analysis: `v5_tuned_logic`
### 1. Attributes & Purpose
`v5_tuned_logic` was the direct successor to `v3_configurable` and represented the first attempt to apply automated hyperparameter tuning to the new, flexible model architecture. Its purpose was not to introduce new logic, but to take the existing framework (tiered rates, overspending penalties, and basic bonuses) and find an "optimal" set of parameters using the `trainer/tuner.py` script. The default values in `trainer/models/v5_tuned_logic.py` reflect the best configuration discovered during this initial tuning phase.

### 2. Performance Analysis
The performance data from `model_performance_tracker.jsonl` and `experiment-log.md` shows that `v5_tuned_logic` failed to produce a significant improvement over its predecessor.
- **Average Absolute Error:** The model's average error consistently remained high, typically in the **$610-$620** range. This is virtually indistinguishable from the performance of the untuned `v3_configurable` model.
- **Match Rate:** It continued to achieve very low exact and close match rates, indicating it was not accurately predicting reimbursements.
- **Tuning Impact:** The `tuning_sensitivity_report_v5_tuned_logic_results.md` shows very low correlation between most parameters and the final score. This, combined with the poor overall results, suggests that the model's performance was not sensitive to small changes in these specific parameters. The core problem was not the parameter values, but the underlying calculation logic itself.

### 3. Conclusion
- **Successes:**
    - **Process Validation:** The primary success of this model was validating the end-to-end tuning and evaluation pipeline. It proved that the system could automatically run experiments, identify a "best" configuration, and save it back into a model file, which was a critical methodological step.
- **Failures:**
    - **Failure to Improve:** The model starkly demonstrated that hyperparameter tuning is not a silver bullet. Applying it to a fundamentally flawed logic structure yielded no meaningful improvement in accuracy.
    - **Strategic Insight:** This failure was crucial, as it shifted the project's focus away from simple parameter optimization and toward a more critical analysis of the calculation logic. It proved that new features and a revised logical structure were needed, paving the way for subsequent models that began to significantly reduce the average error.
