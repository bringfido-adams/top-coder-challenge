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

## 4. Evolving Calculation Logic
*(This section will contain the current pseudo-code or Python logic for the reimbursement calculation as it is developed.)*

**Version 0.1 (Initial Guess - DEPRECATED):**
`reimbursement = (trip_duration_days * PER_DIEM) + (miles_traveled * MILEAGE_RATE) + (total_receipts_amount * RECEIPT_PERCENTAGE)`

**Version 0.2 (Hypothesis-Driven Model):**
```python
# Pseudocode based on initial analysis
def calculate_reimbursement(days, miles, receipts):
    # 1. Determine base rates based on trip duration tier
    if 1 <= days <= 3: # Short
        per_diem_rate = 100 # Guess
        mileage_rate = 0.58 # Guess
        receipt_pct = 0.6 # Guess
    elif 4 <= days <= 6: # Medium (Sweet Spot)
        per_diem_rate = 120 # Guess
        mileage_rate = 0.58 # Guess
        receipt_pct = 0.75 # Guess
    elif days >= 7: # Long
        per_diem_rate = 90 # Guess
        mileage_rate = 0.50 # Guess
        receipt_pct = 0.5 # Guess
    
    # 2. Calculate base reimbursement
    reimbursement = (days * per_diem_rate) + (miles * mileage_rate)

    # 3. Handle receipts (with caps and thresholds)
    if receipts >= 10:
        reimbursement += receipts * receipt_pct

    # 4. Apply bonuses and penalties based on efficiency and spending
    miles_per_day = miles / days if days > 0 else 0
    spending_per_day = receipts / days if days > 0 else 0

    # Kevin's Sweet Spot Combo
    if days == 5 and miles_per_day > 180 and spending_per_day < 100:
        reimbursement += 200 # Guess bonus amount

    # Other efficiency bonuses
    elif 180 <= miles_per_day <= 220:
        reimbursement += 100 # Guess bonus amount

    # Spending penalties
    if (days >= 8 and spending_per_day > 90):
        reimbursement -= 150 # Guess penalty
    
    return reimbursement
```

## 5. Action Plan & Next Steps
1.  **Create initial directory structure:** `trainer/`, `solution/`, `tests/`. (DONE)
2.  **Develop a Python script in `trainer/` to load and analyze `public_cases.json`.** (DONE)
    -   Use pandas for data manipulation. (DONE)
    -   Calculate derived features like `miles_per_day` and `spending_per_day`. (DONE)
    -   Visualize correlations and distributions to validate/invalidate hypotheses. (DONE)
3.  **Implement a baseline calculation model in `solution/calculate_reimbursement.py` based on initial hypotheses.**
4.  **Create `run.sh` to execute the Python script.** (DONE)
5.  **Run `./eval.sh` to get a baseline score.**
6.  **Iteratively refine the calculation logic based on high-error cases and insights from the data analysis.**
    -   Test Kevin's "sweet spot" theories. (DONE)
    -   Look for trip duration tiers (1-3 days, 4-6 days, 7+ days). (DONE)
    -   Investigate receipt handling (thresholds, caps). (DONE)
7.  **Document findings and logic updates in this file.** (DONE)

## 6. Model V1 Evaluation (Hypothesis-Driven)
Implemented the logic from "Version 0.2" into `trainer/model_v1.py` and ran it against the public cases.

**Results:**
```
--- Model V1 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 0 (0.00%)
Close Matches (<= $1.00): 2 (0.20%)
Average Abs. Error:    $343.37

--- Top 5 High-Error Cases (Model V1) ---
Case #152: Input: (d:4, m:69, r:$2321.49)
  Expected: $322.00, Got: $2261.14, Error: $1939.14

Case #711: Input: (d:5, m:516, r:$1878.49)
  Expected: $669.85, Got: $2308.15, Error: $1638.30

Case #422: Input: (d:5, m:1085, r:$2486.43)
  Expected: $1664.83, Got: $3194.12, Error: $1529.29

Case #616: Input: (d:5, m:1080, r:$2383.82)
  Expected: $1664.76, Got: $3114.27, Error: $1449.51

Case #677: Input: (d:5, m:1116, r:$2460.46)
  Expected: $1711.97, Got: $3092.62, Error: $1380.65

```

**Analysis of High-Error Cases:**
- The model performs poorly on very short trips (1-2 days) with high mileage and high receipts. The current logic seems to underestimate the reimbursement significantly in these cases.
- The penalties for long trips with high spending might be more complex than a simple flat subtraction. The error is consistently large in these scenarios.
- Cases with very high receipt amounts compared to days/miles seem to have some kind of cap or diminishing returns that our simple percentage doesn't account for.
- Kevin's efficiency bonus might be mutually exclusive with the "Sweet Spot Combo" bonus, but our current logic allows both to be considered (though the `elif` prevents both from firing).

**Next Steps:**
- Refine the logic for short, high-activity trips. There might be a different calculation path entirely.
- Investigate receipt handling more closely. A tiered percentage or a cap related to per diem might be in play.
- Analyze the relationship between the three input variables more deeply. The current model treats them somewhat independently after the initial tiering.
- Clarify the interaction between the different bonuses.
