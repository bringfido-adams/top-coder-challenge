def calculate_reimbursement(days, miles, receipts):
    """
    Calculates the reimbursement amount based on the v0.2 hypotheses.
    """
    # Handle division by zero edge case
    if days <= 0:
        return 0.0

    # 1. Determine base rates based on trip duration tier
    if 1 <= days <= 3:  # Short
        per_diem_rate = 100
        mileage_rate = 0.58
        receipt_pct = 0.6
    elif 4 <= days <= 6:  # Medium (Sweet Spot)
        per_diem_rate = 120
        mileage_rate = 0.58
        receipt_pct = 0.75
    else:  # Long (days >= 7)
        per_diem_rate = 90
        mileage_rate = 0.50
        receipt_pct = 0.5

    # 2. Calculate base reimbursement
    reimbursement = (days * per_diem_rate) + (miles * mileage_rate)

    # 3. Handle receipts (with caps and thresholds)
    if receipts >= 10:
        reimbursement += receipts * receipt_pct

    # 4. Apply bonuses and penalties based on efficiency and spending
    miles_per_day = miles / days
    spending_per_day = receipts / days

    # Kevin's Sweet Spot Combo
    if days == 5 and miles_per_day > 180 and spending_per_day < 100:
        reimbursement += 200  # Bonus

    # Other efficiency bonuses
    elif 180 <= miles_per_day <= 220:
        reimbursement += 100  # Bonus

    # Spending penalties
    if days >= 8 and spending_per_day > 90:
        reimbursement -= 150  # Penalty

    return reimbursement
