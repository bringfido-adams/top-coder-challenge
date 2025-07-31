def calculate_reimbursement(days, miles, receipts):
    """
    Calculates the reimbursement amount based on the v2 hypotheses.
    This version introduces penalties for overspending based on Kevin's interview.
    """
    if days <= 0:
        return 0.0

    # Derived features are calculated upfront for multiple uses
    miles_per_day = miles / days if days > 0 else 0
    spending_per_day = receipts / days if days > 0 else 0

    # 1. Determine base rates and spending limits by tier
    if 1 <= days <= 3:  # Short
        per_diem_rate = 100
        mileage_rate = 0.58
        receipt_pct = 0.6
        spending_limit = 75
    elif 4 <= days <= 6:  # Medium
        per_diem_rate = 120
        mileage_rate = 0.58
        receipt_pct = 0.75
        spending_limit = 120
    else:  # Long (days >= 7)
        per_diem_rate = 90
        mileage_rate = 0.50
        receipt_pct = 0.5
        spending_limit = 90

    # 2. Check for overspending penalty
    # Hypothesis: Overspending negates receipt reimbursement and halves per-diem.
    is_overspending = spending_per_day > spending_limit

    if is_overspending:
        per_diem_rate /= 2

    # 3. Calculate base reimbursement
    reimbursement = (days * per_diem_rate) + (miles * mileage_rate)

    # 4. Handle receipts (only if not overspending and receipts are significant)
    if not is_overspending and receipts >= 10:
        reimbursement += receipts * receipt_pct

    # 5. Apply bonuses
    # Kevin's "Sweet Spot Combo": 5 days, >180 miles/day, <$100/day spending
    if days == 5 and miles_per_day > 180 and spending_per_day < 100:
        reimbursement += 200  # Bonus
    # Kevin's general efficiency bonus
    elif 180 <= miles_per_day <= 220:
        reimbursement += 100  # Bonus

    return reimbursement
