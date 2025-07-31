# This model is v14_iter_7, an iteration on v13_iter_6.
# The goal is to evolve the flat efficiency bonus into a tiered system.
def get_config():
    """
    Returns the default configuration for the v14_iter_7 model.
    These parameters are copied from v13_iter_6, but the single
    efficiency_bonus_amount is replaced with a tiered bonus system.
    """
    return {
        # --- Duration Tiers ---
        # Trips are categorized as short, medium, or long.
        'duration_tier_medium': 4,  # Trips >= this many days are medium.
        'duration_tier_long': 7,    # Trips >= this many days are long.
        # --- Per Diem Rates (Copied from v13) ---
        # Base daily reimbursement amount.
        'per_diem_short': 102.5157,
        'per_diem_medium': 140.0,
        'per_diem_long': 90.0799,
        # --- Mileage Rates (Copied from v13) ---
        # Reimbursement per mile traveled.
        'mileage_rate_short': 0.6292,
        'mileage_rate_medium': 0.7000,
        'mileage_rate_long': 0.5037,
        # --- Receipt Handling (Copied from v13) ---
        # Percentage of receipt amount to reimburse.
        'receipt_pct_short': 0.4,
        'receipt_pct_medium': 0.6,
        'receipt_pct_long': 0.3389,
        'receipt_min_threshold': 10.0,  # Unchanged, appears optimal.
        # --- Overspending Penalties (Copied from v13) ---
        # Daily spending limits beyond which penalties apply.
        'spending_limit_short': 60.0,
        'spending_limit_medium': 100.0,
        'spending_limit_long': 105.0,
        # This was a sensitive parameter. Value confirmed by recent tuning reports.
        'overspending_per_diem_multiplier': 0.7957,
        # --- Bonuses ---
        # NEW: Tiered efficiency bonuses for miles/day in a sweet spot.
        'efficiency_bonus_short': 100.0,  # To be tuned
        'efficiency_bonus_medium': 100.0, # To be tuned
        'efficiency_bonus_long': 100.0,   # To be tuned
        'efficiency_bonus_min_miles_per_day': 180,
        'efficiency_bonus_max_miles_per_day': 220,
        # Specific "Sweet Spot" combo bonus (Kevin's interview).
        'sweet_spot_combo_bonus_amount': 200.0,
        'sweet_spot_combo_days': 5,
        'sweet_spot_combo_min_miles_per_day': 180,
        'sweet_spot_combo_max_spending_per_day': 100,
        # --- Interaction Term (from v13) ---
        # Based on Kevin's interview: rewards high miles/day vs. low spending/day
        'efficiency_spending_interaction_factor': 0.1, # To be tuned
    }
def calculate_reimbursement(days, miles, receipts, config):
    """
    Calculates reimbursement using a flexible configuration dictionary.
    This model evolves v13 by applying a tiered efficiency bonus based on trip duration.
    :param int days: The number of days for the trip.
    :param int miles: The number of miles traveled.
    :param float receipts: The total amount of receipts.
    :param dict config: A dictionary of parameters to control the calculation.
    :return: The calculated reimbursement amount.
    :rtype: float
    """
    if days <= 0:
        return 0.0
    # Calculate derived features for use in logic
    miles_per_day = miles / days if days > 0 else 0
    spending_per_day = receipts / days if days > 0 else 0
    # 1. Determine trip tier and get base rates from config
    if 1 <= days < config['duration_tier_medium']:  # Short Trip
        per_diem_rate = config['per_diem_short']
        mileage_rate = config['mileage_rate_short']
        receipt_pct = config['receipt_pct_short']
        spending_limit = config['spending_limit_short']
        efficiency_bonus = config.get('efficiency_bonus_short', 0.0)
    elif config['duration_tier_medium'] <= days < config['duration_tier_long']:  # Medium Trip
        per_diem_rate = config['per_diem_medium']
        mileage_rate = config['mileage_rate_medium']
        receipt_pct = config['receipt_pct_medium']
        spending_limit = config['spending_limit_medium']
        efficiency_bonus = config.get('efficiency_bonus_medium', 0.0)
    else:  # Long Trip
        per_diem_rate = config['per_diem_long']
        mileage_rate = config['mileage_rate_long']
        receipt_pct = config['receipt_pct_long']
        spending_limit = config['spending_limit_long']
        efficiency_bonus = config.get('efficiency_bonus_long', 0.0)
    # 2. Check for overspending penalty
    is_overspending = spending_per_day > spending_limit
    if is_overspending:
        per_diem_rate *= config['overspending_per_diem_multiplier']
    # 3. Calculate base reimbursement from per diem and mileage
    reimbursement = (days * per_diem_rate) + (miles * mileage_rate)
    # 4. Handle receipts (only if not overspending and receipts are significant)
    if not is_overspending and receipts >= config['receipt_min_threshold']:
        reimbursement += receipts * receipt_pct
    # 5. Apply bonuses based on efficiency and other sweet spots
    # Note: The current logic assumes sweet spot combo and efficiency bonus are mutually exclusive.
    # The 'elif' ensures only one of these bonuses is applied.
    # Kevin's "Sweet Spot Combo"
    if (days == config['sweet_spot_combo_days'] and
            miles_per_day > config['sweet_spot_combo_min_miles_per_day'] and
            spending_per_day < config['sweet_spot_combo_max_spending_per_day']):
        reimbursement += config['sweet_spot_combo_bonus_amount']
    # Kevin's general efficiency bonus (now tiered)
    elif (config['efficiency_bonus_min_miles_per_day'] <= miles_per_day <= config['efficiency_bonus_max_miles_per_day']):
        reimbursement += efficiency_bonus
    # 6. Apply interaction bonus (Kevin's theory: efficiency vs. spending)
    if spending_per_day > 0:
        interaction_bonus = (miles_per_day / spending_per_day) * config.get('efficiency_spending_interaction_factor', 0.0)
        reimbursement += interaction_bonus
    return reimbursement
