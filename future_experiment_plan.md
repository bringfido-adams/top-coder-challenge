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
