# Future Experiment Plan
This document outlines proposed experiments and enhanced analysis strategies based on the findings in `model_analysis_report.md`.

## Key Takeaways & Strategic Direction

A comprehensive review of the `model_analysis_report.md` reveals a clear and critical strategic insight: the project's most significant performance gains were achieved through simple, targeted adjustments, while complex feature engineering consistently led to performance regression or volatile, uninterpretable models.

The history of models `v13` through `v22` represents a long, costly, and ultimately failed detour into excessive complexity. Features such as `efficiency_spending_interaction_factor`, tiered efficiency bonuses, and particularly the `overspending_penalty_rate` system, proved to be strategic dead ends. These models either performed worse than simpler predecessors, introduced new and severe failure modes (like producing negative reimbursements), or achieved high scores through fragile, "black box" configurations that were not based on sound, reverse-engineered logic.

In stark contrast, the most important breakthrough of the entire project was the accidental discovery within **model `v12_iter_5`**. The automated tuner, by setting the `overspending_per_diem_multiplier` to a value greater than 1, transformed a long-held "penalty" into a "bonus." This single change was responsible for the largest drop in average error and established a new performance baseline.

Therefore, the strategic direction for all future experiments is clear:

1.  **Abandon Complexity:** The architectural paths of models `v13`-`v22` are to be considered failed experiments. The features introduced in these models (`overspending_penalty_rate`, `efficiency_spending_interaction_factor`, etc.) should be abandoned.
2.  **Return to First Principles:** All future work must build upon the core, successful insight from model `v12`. The "overspending bonus" is the most promising lead and must be the central focus of our next phase of experimentation.

The following experiments are designed to systematically explore, refine, and enhance the logic of the `v12` model, with a focus on creating a robust, interpretable, and high-performing solution.

## Core Principles for Future Experiments
To ensure future work remains productive and avoids repeating past mistakes, all subsequent experiments will adhere to the following principles, codified from the lessons in `model_analysis_report.md`:

1.  **Abandon Failed Features:** The feature set associated with models `v13` through `v22` is to be considered a strategic dead end. Specifically, the following parameters and their associated logic must be permanently abandoned:
    *   `overspending_penalty_rate`
    *   `overspending_receipt_pct_multiplier`
    *   `efficiency_spending_interaction_factor`
    *   Tiered efficiency bonuses (`efficiency_bonus_short`, `efficiency_bonus_medium`, etc.)
    *   Tiered interaction factors (`interaction_factor_short`, etc.)
    These features consistently led to performance regression, introduced severe failure modes (e.g., negative reimbursements), and created uninterpretable "black box" models.

2.  **Focus on the "Overspending Bonus":** The single most significant breakthrough was the discovery that the `overspending_per_diem_multiplier` acted as a *bonus* (value > 1), not a penalty. All future experiments must treat the `v12` model's logic as the new baseline and focus on understanding, refining, and building upon this core insight.

3.  **Prioritize Simplicity and Interpretability:** The high-performing but volatile `v17` model demonstrated the dangers of complexity. A model that achieves a low average error by introducing new, severe failure modes is not a true improvement. Future models must be simple, logical, and produce predictable results. Success will be judged not just on average error, but also on the absence of catastrophic failures and the interpretability of the logic.

4.  **Isolate Variables and Test Methodically:** Experiments must be designed to test one new hypothesis or feature at a time. Each new component will be tested against the stable `v12`-based logic to clearly measure its impact. This avoids the "kitchen sink" approach that obscured cause-and-effect in later models and ensures that any gains are attributable to a specific, understandable change.
