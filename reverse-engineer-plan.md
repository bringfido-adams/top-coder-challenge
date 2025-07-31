# Reverse Engineering Plan: ACME Reimbursement System
This document tracks the process of reverse-engineering the legacy ACME travel reimbursement system. It will be updated with hypotheses, findings, and the evolving logic of our Python implementation.
## 1. Initial Hypotheses
Based on a preliminary review of `PRD.md`, `INTERVIEWS.md`, and `public_cases.json`.
-   **Per Diem:** There is likely a daily rate for trip duration. This rate might change based on trip length (e.g., lower rate for very long trips).
-   **Mileage Rate:** There's a reimbursement rate per mile traveled. This could be a flat rate or it could have tiers.
-   **Receipts:** Receipts are factored in, but not always at 100%. There might be caps, thresholds, or percentage-based calculations. The interviews suggest small receipts are ignored.
-   **Bonuses/Penalties:** Certain combinations of trip duration, mileage, and spending trigger bonuses or penalties.
-   **Calculation Paths:** The system may use different formulas (paths) based on trip characteristics (e.g., short vs. long trips, high vs. low mileage).
-   **"Bugs" / Quirks:** The PRD mentions preserving bugs. These could be floating-point inaccuracies, incorrect thresholds, or other strange logic.
## 2. Analysis of `INTERVIEWS.md`
### Key Takeaways:
-   **Dave (Finance):**
    -   Small receipts (< $10) are often ignored.
    -   Mileage rate seems to be around $0.55/mile, but not always.
    -   Per diem seems to be around $120/day, but also inconsistent.
    -   Believes there's a "fuzz factor" or randomness.
    -   Mentions a "lunar cycle" correlation, but this seems like a red herring or a joke.
-   **Jennifer (HR):**
    -   Longer trips don't always mean higher reimbursement.
    -   "Sweet spot" for trip length seems to be 4-6 days.
    -   Confirms the "small receipts" issue.
    -   Suggests Sales department gets better results (possibly due to understanding the system).
-   **Kevin (Procurement):**
    -   **Efficiency is key:** `miles_traveled / trip_duration_days`.
    -   Sweet spot for miles/day is 180-220.
    -   **Spending per day is critical:** `total_receipts_amount / trip_duration_days`.
    -   Optimal spending ranges:
        -   Short trips (<4 days): < $75/day
        -   Medium trips (4-6 days): < $120/day
        -   Long trips (>6 days): < $90/day
    -   Identified specific combinations:
        -   **Bonus:** 5-day trips, >180 miles/day, <$100/day spending.
        -   **Penalty:** 8+ day trips with high spending.
    -   Believes there are at least six different calculation paths based on clustering.
## 3. Analysis of `public_cases.json`
*(Analysis based on the output of `trainer/analyzer.py`.)*
-   **Correlations:**
    -   `expected_output` correlates most strongly with `total_receipts_amount` and `trip_duration_days`.
    -   `miles_traveled` has a moderate positive correlation.
    -   Derived features like `spending_per_day` and `miles_per_day` also show correlation, suggesting they are important components.
-   **Trip Duration Tiers:**
    -   Jennifer's hypothesis about a "sweet spot" for 4-6 day trips is supported by the data. The average `reimbursement_per_day` is highest for this group.
    -   Very long trips (>10 days) have a noticeably lower `reimbursement_per_day` than other tiers.
-   **Receipt Handling:**
    -   Dave's observation about small receipts (<$10) seems correct. Cases with small receipts have a lower average reimbursement compared to a simple baseline than cases with larger receipts, suggesting they are ignored or penalized.
-   **Kevin's Hypotheses:**
    -   **Efficiency Sweet Spot:** Kevin's theory about an efficiency sweet spot (180-220 miles/day) is strongly supported. Cases within this range show a significantly higher reimbursement relative to baseline.
    -   **Optimal Spending:** The concept of optimal spending per day based on trip duration holds true. Cases adhering to these limits receive a better reimbursement.
    -   **Sweet Spot Combo:** The specific combination Kevin identified (5 days, >180 miles/day, <$100/day spending) shows a very large positive deviation from baseline, confirming it as a major bonus condition.
-   **Conclusion:** The system is not a simple linear model. It uses conditional logic based on trip duration, efficiency (miles/day), and spending rates (spending/day) to determine the final reimbursement. There appear to be multiple "paths" or sets of rules.

## 4. Methodology: Modular & Iterative Modeling
The previous approach of creating a new, monolithic Python file for each experimental model (`model_v1.py`, `model_v2.py`, etc.) is being replaced. The new strategy is a modular, parameter-driven, and iterative process designed for systematic refinement.

### Guiding Principles
- **Modularity:** The core calculation logic will be separated from the parameters that control it. This allows for rapid experimentation without rewriting the model for every new hypothesis.
- **Iterative Refinement:** We will start with a simple baseline model and progressively add complexity. Each new piece of logic (e.g., tiered rates, bonuses, penalties) will be introduced as a new set of parameters to be tested and tuned.
- **Verifiability:** Each experiment will be automatically evaluated against the `public_cases.json` dataset, and the results (exact matches, average error) will be tracked in this document to measure progress objectively.

### Agent Development Notice
**AI agents must not modify the core challenge files provided by the user.** This includes `README.md`, `PRD.md`, `INTERVIEWS.md`, `public_cases.json`, `private_cases.json`, `eval.sh`, and `generate_results.sh`. The purpose of this project is to reverse-engineer the system, not to alter the problem definition.

## 5. Core Model & Parameterization
A single, configurable model will be developed in `solution/calculate_reimbursement.py`. Its behavior will be controlled by a set of variables (parameters) that can be easily modified and passed to the function.

**Example Model Structure (Conceptual):**
```python
def calculate_reimbursement(days, miles, receipts, params):
    # params is a dictionary containing all tunable variables
    
    # 1. Determine tier based on days
    tier = get_tier(days, params['duration_tiers'])

    # 2. Get base rates for the determined tier
    per_diem_rate = params['per_diem_rates'][tier]
    mileage_rate = params['mileage_rates'][tier]
    
    # 3. Calculate base reimbursement
    reimbursement = (days * per_diem_rate) + (miles * mileage_rate)
    
    # ... more logic using other values from params ...
    
    return reimbursement
```

## 6. Experimentation Plan
This section will track the series of experiments to tune the model's parameters and evolve its logic.

1.  **Create a flexible modeling framework.**
    -   Develop a `trainer/model_tuner.py` script.
    -   This script will define different parameter configurations (experiments).
    -   It will call the core `solution/calculate_reimbursement.py` with each configuration.
    -   It will run the evaluation and report which configuration performs best.
2.  **Experiment 1: Isolate Base Rates.**
    -   **Hypothesis:** The primary components are a per diem and a mileage rate, tiered by trip duration.
    -   **Model:** A simple tiered model without complex receipt logic or bonuses.
    -   **Variables to Tune:** `per_diem_short`, `per_diem_medium`, `per_diem_long`, `mileage_short`, `mileage_medium`, `mileage_long`.
    -   **Goal:** Find the optimal base rates that minimize average error for a simple model.
3.  **Experiment 2: Introduce Receipt Logic.**
    -   **Hypothesis:** Receipts are reimbursed at different percentage rates based on tiers, and small receipts are ignored.
    -   **Model:** Add receipt-handling logic to the baseline model from Experiment 1.
    -   **Variables to Tune:** `receipt_pct_short`, `receipt_pct_medium`, `receipt_pct_long`, `receipt_min_threshold`.
    -   **Goal:** Refine receipt parameters while holding base rates constant.
4.  **Experiment 3: Test Overspending Penalties.**
    -   **Hypothesis:** Exceeding a daily spending limit (`receipts / days`) invokes a penalty.
    -   **Model:** Add penalty logic. The penalty itself might be a reduction in per diem, a fixed amount, or a multiplier.
    -   **Variables to Tune:** `spending_limit_short`, `spending_limit_medium`, `spending_limit_long`, `penalty_type` (e.g., 'per_diem_halved'), `penalty_amount`.
    -   **Goal:** Determine the nature and magnitude of overspending penalties.
5.  **Subsequent Experiments:**
    -   Introduce and tune bonus parameters (e.g., "Efficiency Sweet Spot", "Sweet Spot Combo").
    -   Investigate more complex interactions and edge cases identified in high-error cases.
    -   Each new feature will be a new set of parameters to tune. Results will be logged here to show a clear progression.
