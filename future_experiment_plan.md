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
## Experiment Series A: Stabilizing the v12 Breakthrough
The accidental discovery of the "overspending bonus" in model `v12_iter_5` represents the single greatest performance leap in this project. However, its accidental nature means it is fragile; a future tuning run could easily "un-discover" it, causing a major regression. The following experiments are designed to lock in this gain, establish a new stable baseline, and systematically build upon it.
### Experiment A1: Create a Stable `v12`-based Baseline (`v23_v12_baseline`)
*   **Purpose:** To create a new, non-configurable baseline model that hardcodes the successful "overspending bonus" logic from `v12`. This model will act as a safeguard against future performance regressions.
*   **Method:**
    1.  Create a new model file, `trainer/models/v23_v12_baseline.py`.
    2.  This model will be a copy of `v12_iter_5`, but its `get_config()` will hardcode the exact parameter set from the breakthrough run (documented in `experiment-log.md`), particularly the `overspending_per_diem_multiplier` > 1.
    3.  The model's core logic will be identical to `v12_iter_5`.
*   **Goal:** To establish a reliable, high-performing baseline that is immune to the random tuner accidentally reverting this critical insight. This model will serve as the foundation against which all future feature experiments are measured, ensuring that progress is always built upon our most important discovery.
### Experiment A2: Systematic Re-tuning of Core Rates
*   **Purpose:** With the "overspending bonus" locked in place by the new `v23_v12_baseline` model, this experiment will perform a comprehensive re-tuning of the foundational rate parameters.
*   **Hypothesis:** The previously "optimal" values for `per_diem` and `mileage_rate` tiers were found when the model was fundamentally flawed (i.e., when it was penalizing overspending). Re-tuning these core rates in the new, correct context of the overspending *bonus* is highly likely to yield a different, more effective set of parameters and further reduce the average error.
*   **Method:**
    1.  Use `v23_v12_baseline` as the starting point.
    2.  Run a focused hyperparameter tuning experiment (`run_experiments.sh`) that *only* varies the six core rate parameters: `per_diem_short`, `per_diem_medium`, `per_diem_long`, `mileage_rate_short`, `mileage_rate_medium`, and `mileage_rate_long`.
    3.  All other parameters, especially `overspending_per_diem_multiplier`, will remain fixed.
*   **Goal:** To re-optimize the foundational reimbursement calculations on top of the stable `v12` logic, creating an even more accurate baseline before proceeding to test new features.
## Experiment Series B: Hypothesis-Driven Feature Introduction
With a stable `v12`-based model established, the next logical step is to methodically test new, simple features. This series of experiments is designed to build upon the baseline, one hypothesis at a time, to see if clean, interpretable features can provide a performance lift without introducing the volatility and complexity that plagued models `v13`-`v22`.
### Experiment B1: Test a Simple, Non-Tiered Efficiency Bonus
*   **Purpose:** To test if a single, globally-applied efficiency bonus can improve performance on cases where travelers are highly efficient, without the complexity of tiered bonuses.
*   **Hypothesis:** The previous tiered efficiency bonuses (`efficiency_bonus_short`, etc.) may have been too complex or poorly tuned. A simpler approach—a single bonus for any trip that meets a clear efficiency benchmark—might provide a more consistent and interpretable performance gain.
*   **Method:**
    1.  Create a new model, `v24_simple_efficiency_bonus`, which inherits its core logic from `v23_v12_baseline`.
    2.  Add a new, non-tiered bonus calculation. If `miles_per_day` exceeds a tunable threshold (e.g., `efficiency_threshold_miles_per_day`), a flat bonus amount (e.g., `simple_efficiency_bonus_amount`) is added to the reimbursement.
    3.  The model's `get_config()` will add these two new parameters to the dictionary.
    4.  Run a focused hyperparameter tuning experiment that varies *only* these two new parameters against the fixed baseline configuration.
*   **Goal:** To determine if a simple, understandable efficiency incentive provides a clean performance lift. Success would be measured by a reduction in average error without a significant increase in error for any specific subset of cases, proving the feature's value.
### Experiment B2: Test a "Sweet Spot Combo" Bonus
*   **Purpose:** To validate and refine the "Sweet Spot Combo" bonus identified by Kevin in the interviews and previously implemented in early models.
*   **Hypothesis:** The original "Sweet Spot Combo" bonus was a powerful feature, but its effectiveness may have been masked or confounded by other flawed logic in earlier models. Testing it in isolation on top of the stable `v23` baseline will clarify its true impact.
*   **Method:**
    1.  Create a new model, `v25_sweet_spot_bonus`, inheriting from `v23_v12_baseline`.
    2.  Re-introduce the logic for the "Sweet Spot Combo" bonus, controlled by tunable parameters (e.g., `sweet_spot_days`, `sweet_spot_min_miles_per_day`, `sweet_spot_max_spending_per_day`, `sweet_spot_bonus_amount`).
    3.  Run a focused tuning experiment on these parameters while keeping the baseline rates fixed.
*   **Goal:** To isolate and quantify the exact performance contribution of this specific, high-potential bonus. If successful, it provides another robust, logical feature to add to the final model.
## Proposed Enhancements to Reporting and Analysis
To support the methodical, hypothesis-driven approach outlined above, the project's analytical toolchain must be enhanced. The current system successfully logs experiments but lacks deeper analytical capabilities to automatically surface insights and prevent strategic drift. The following enhancements are proposed to provide more robust guidance for future model development.
### Proposal C1: Automated High-Error Case Clustering
*   **Problem:** The current `evaluate.py` script identifies and lists the top 5 high-error cases, but performs no further analysis. This requires a manual, time-consuming review to spot patterns. As a result, critical model flaws, like the one discovered in `v18` that produced negative reimbursements, might only be noticed by chance.
*   **Proposed Solution:** Enhance `trainer/reporter.py` (or create a new analysis script) to perform automated clustering on high-error cases. After an evaluation run, this tool would:
    1.  Collect all cases where the error exceeds a defined threshold (e.g., >$200).
    2.  Use simple clustering algorithms (e.g., k-means or rule-based bucketing) on the input features (`days`, `miles`, `receipts`, and derived metrics like `miles_per_day`).
    3.  Generate a summary report that identifies common characteristics of failing test cases (e.g., "Cluster 1: 85% of high-error cases for trips < 3 days with high receipt values").
*   **Goal:** To move from a simple list of failing cases to an automated summary of *types* of failing cases, immediately highlighting where the model's logic is weakest and guiding the next development cycle.
### Proposal C2: Systematic Regression Testing and Reporting
*   **Problem:** The project has experienced significant performance regressions (e.g., `v13`-`v16`) by pursuing new features while failing to build upon the most significant prior breakthrough (`v12`). The current reporting does not explicitly flag these regressions.
*   **Proposed Solution:**
    1.  Modify `run_experiments.sh` to always run an evaluation against a designated "stable baseline" model (e.g., the best-performing `v12_iter_5` configuration) in addition to the model being tested.
    2.  Enhance `evaluate.py` to accept two model evaluation results. It would then generate a comparative report that explicitly highlights regressions.
    3.  The report appended to `experiment-log.md` would include a new "Regression Analysis" section, stating: "This model's average error is $X higher/lower than the baseline" and "This model introduced new failures on N cases that the baseline handled correctly."
*   **Goal:** To make performance regressions impossible to ignore, ensuring that every new model is strictly evaluated against the best-known stable model. This codifies the "do no harm" principle and prevents strategic drift.
### Proposal C3: A/B Feature Testing Framework
*   **Problem:** The current plan involves creating new model files (`v24_...`, `v25_...`) for each new feature idea. This is brittle, leads to code duplication, and makes it hard to test combinations of features.
*   **Proposed Solution:** Refactor the core model logic to be driven by "feature flags" within the configuration file.
    1.  The `calculate_reimbursement` function would be modified to check for boolean flags in its `config` dictionary (e.g., `"feature_simple_efficiency_bonus": true`).
    2.  The core logic for a feature would only execute if its corresponding flag is active.
    3.  `trainer/tuner.py` would be enhanced to not only tune parameter values but also to run trials that systematically turn these feature flags on and off.
*   **Goal:** To create a robust A/B testing framework for new logic. This would allow for the methodical isolation of a feature's impact, testing for interactions between features, and avoiding the proliferation of nearly-identical model files, thereby adhering more closely to the "Isolate Variables" principle.
*   **Decision (Not Implementing):** This proposal will not be implemented. While a feature-flag system offers flexibility, it obscures the historical evolution of the model. The current approach of creating one distinct model file for each significant logical experiment (e.g., `v24_simple_efficiency_bonus.py`) provides a clear, traceable, and permanent record of what was tested. This explicit history is critical for the autonomous agent to analyze past results, understand which feature combinations were successful, and avoid repeating failed experiments. A feature-flag system would collapse this history into a series of configuration changes, making it much harder to reason about the project's trajectory. Therefore, to ensure long-term analytical clarity and prevent strategic drift, the 'one model per experiment' paradigm will be maintained.
### Proposal C4: Granular Sensitivity Reporting
*   **Problem:** The current `tuning_sensitivity_report.md` provides a global analysis of parameter sensitivity across all 1,000 test cases. While useful, this global view can mask or average out critical insights. A parameter might be highly influential for one specific type of trip (e.g., short, low-mileage) but have a negligible effect on another (e.g., long, high-mileage). Without the ability to analyze these subsets, we cannot perform targeted tuning for specific failure modes.
*   **Proposed Solution:** Enhance the tuning pipeline to generate sensitivity reports on filtered subsets of test data. The most efficient way to achieve this is by filtering the cases *before* the tuning trials are run.
    1.  **Modify `trainer/tuner.py`:** Add logic to accept an optional command-line argument for case filtering (e.g., `--case-filter "case.days > 6 and case.miles < 500"`). A new helper function in `trainer/runner.py` would parse these filter strings and apply them to the list of `Case` objects.
    2.  **Filter Before Tuning:** Inside `tuner.py`, before initiating the tuning loop, the script would load `public_cases.json` and immediately apply the filter. This creates a smaller, targeted list of cases for the experiment.
    3.  **Run Sliced Trials:** All subsequent hyperparameter trials for that specific run would be evaluated *only* against the filtered subset of cases. The resulting `avg_error`, `score`, and other metrics passed to `trainer/reporter.py` would therefore reflect performance exclusively on the data slice.
    4.  **Modify `run_experiments.sh`:** Update the script to accept the `--case-filter` argument and pass it along to `trainer/tuner.py`. This would enable generating slice-specific reports, e.g., `./run_experiments.sh v12_iter_5 tuning_report_long_trips.md --case-filter "days > 6"`.
*   **Goal:** To unlock a more granular level of analysis. This will allow us to answer targeted questions like, "For the high-error long-duration trips, is `per_diem_long` or `mileage_rate_long` the more sensitive parameter?" This provides a powerful tool for diagnosing and fixing model weaknesses for specific data segments, moving beyond one-size-fits-all tuning.
### Proposal C5: Calculation Path Tracing
*   **Problem:** When a model produces an unexpected or incorrect result for a specific case, it can be extremely difficult to understand *why*. The final reimbursement value is a single number that obscures the complex sequence of conditional branches, intermediate calculations, and applied bonuses or penalties that led to it. Debugging becomes a manual, time-consuming process of adding print statements to the model's code, which is inefficient and not easily repeatable. This makes diagnosing subtle logic flaws, like the one in `v18` that produced negative reimbursements, a significant challenge without extensive manual investigation.
*   **Proposed Solution:** Introduce a "Calculation Path Tracing" mode into the core model logic. This would be implemented as an optional, verbose logging system that can be activated on demand.
    1.  **Modify Model Logic:** The `calculate_reimbursement` function in the base model (and subsequently inherited by new models) would be updated to accept an optional `trace_log=None` argument. The `trace_log` would be a list object.
    2.  **Collect Trace Data:** Inside the function, if `trace_log` is not `None`, the model would append strings to it at each key decision point or calculation step. For example:
        *   `trace_log.append(f"Input: (d:{days}, m:{miles}, r:${receipts})")`
        *   `trace_log.append(f"Determined TIER_LONG (days > {config['duration_tier_long']})")`
        *   `trace_log.append(f"Base per diem calc: {days} * {per_diem_rate} = {reimbursement}")`
        *   `trace_log.append(f"Spending per day ({spending_per_day:.2f}) > limit ({spending_limit:.2f}). Applying overspending logic.")`
        *   `trace_log.append(f"Applying overspending bonus: {bonus_amount:.2f}")`
3.  **Enhance `trainer/evaluate.py`:** The evaluation script would be given a new command-line flag, such as `--trace-case <case_number>`. When this flag is used, the script would evaluate *only* that specific case, passing an empty list as the `trace_log` argument. After the calculation, it would print the detailed, human-readable trace log to the console.
*   **Goal:** To create a powerful, built-in "debugger" for the model logic. This would dramatically accelerate the process of diagnosing failures, understanding the precise impact of a new feature, and verifying that the model's calculations are behaving exactly as intended. It moves debugging from an ad-hoc activity to a standardized, transparent, and repeatable part of the development and analysis workflow.
