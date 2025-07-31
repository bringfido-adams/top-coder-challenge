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

*(This section will be populated with findings from data analysis scripts.)*

-   [ ] Analyze correlation between inputs and output.
-   [ ] Test Kevin's hypotheses on `miles_per_day` and `spending_per_day`.
-   [ ] Look for distinct clusters of data that might correspond to different calculation paths.
-   [ ] Check for hard thresholds in trip duration, mileage, and receipt amounts.

## 4. Evolving Calculation Logic

*(This section will contain the current pseudo-code or Python logic for the reimbursement calculation as it is developed.)*

**Version 0.1 (Initial Guess):**

```
reimbursement = (trip_duration_days * PER_DIEM) + (miles_traveled * MILEAGE_RATE) + (total_receipts_amount * RECEIPT_PERCENTAGE)
```

## 5. Action Plan & Next Steps

1.  **Create initial directory structure:** `trainer/`, `solution/`, `tests/`.
2.  **Develop a Python script in `trainer/` to load and analyze `public_cases.json`.**
    -   Use pandas for data manipulation.
    -   Calculate derived features like `miles_per_day` and `spending_per_day`.
    -   Visualize correlations and distributions to validate/invalidate hypotheses.
3.  **Implement a baseline calculation model in `solution/calculate_reimbursement.py` based on initial hypotheses.**
4.  **Create `run.sh` to execute the Python script.**
5.  **Run `./eval.sh` to get a baseline score.**
6.  **Iteratively refine the calculation logic based on high-error cases and insights from the data analysis.**
    -   Test Kevin's "sweet spot" theories.
    -   Look for trip duration tiers (1-3 days, 4-6 days, 7+ days).
    -   Investigate receipt handling (thresholds, caps).
7.  **Document findings and logic updates in this file.**
