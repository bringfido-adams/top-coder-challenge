# This model is v22_iter_15, an iteration on v21_iter_14.
# It evolves the single interaction factor into a tiered system based on trip duration.
def get_config():
    """
    Returns the default configuration for the v22_iter_15 model.
    Parameters are copied from v21_iter_14, but the single
    'efficiency_spending_interaction_factor' is replaced with a tiered
    system: 'interaction_factor_short', 'interaction_factor_medium',
    and 'interaction_factor_long'.
    """
    return {
        # --- Duration Tiers (from v12) ---
        'duration_tier_medium': 4,
        'duration_tier_long': 7,
        # --- Per Diem Rates (from v12) ---
        'per_diem_short': 102.5157,
        'per_diem_medium': 140.0,
        'per_diem_long': 90.0799,
        # --- Mileage Rates (from v12) ---
        'mileage_rate_short': 0.6292,
        'mileage_rate_medium': 0.7000,
        'mileage_rate_long': 0.5037,
        # --- Receipt Handling (from v12) ---
        'receipt_pct_short': 0.4,
        'receipt_pct_medium': 0.6,
        'receipt_pct_long': 0.3389,
        'receipt_min_threshold': 10.0,
        # --- Overspending Penalties (from v18 and v16) ---
        'spending_limit_short': 60.0,
        'spending_limit_medium': 100.0,
        'spending_limit_long': 105.0,
        # Proportional penalty rate for dollars overspent per day.
        'overspending_penalty_rate': 0.5,
        # Multiplier for receipt reimbursement when overspending.
        'overspending_receipt_pct_multiplier': 0.5,
        # --- Bonuses (from v12) ---
        'efficiency_bonus_amount': 100.0,
        'efficiency_bonus_min_miles_per_day': 180,
        'efficiency_bonus_max_miles_per_day': 220,
        'sweet_spot_combo_bonus_amount': 200.0,
        'sweet_spot_combo_days': 5,
        'sweet_spot_combo_min_miles_per_day': 180,
        'sweet_spot_combo_max_spending_per_day': 100,
        # --- NEW: Tiered Interaction Term ---
        'interaction_factor_short': 0.1,
        'interaction_factor_medium': 0.1,
        'interaction_factor_long': 0.1,
    }
def calculate_reimbursement(days, miles, receipts, config):
    """
    Calculates reimbursement using a flexible configuration dictionary.
    This model evolves v21 by using a tiered interaction factor.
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
        interaction_factor = config.get('interaction_factor_short', 0.0)
    elif config['duration_tier_medium'] <= days < config['duration_tier_long']:  # Medium Trip
        per_diem_rate = config['per_diem_medium']
        mileage_rate = config['mileage_rate_medium']
        receipt_pct = config['receipt_pct_medium']
        spending_limit = config['spending_limit_medium']
        interaction_factor = config.get('interaction_factor_medium', 0.0)
    else:  # Long Trip
        per_diem_rate = config['per_diem_long']
        mileage_rate = config['mileage_rate_long']
        receipt_pct = config['receipt_pct_long']
        spending_limit = config['spending_limit_long']
        interaction_factor = config.get('interaction_factor_long', 0.0)
    # 2. Calculate base reimbursement from per diem and mileage
    reimbursement = (days * per_diem_rate) + (miles * mileage_rate)
    
    # 3. Check for overspending
    is_overspending = spending_per_day > spending_limit
    
    # 4. Handle receipts, applying a soft penalty if overspending (from v16)
    if receipts >= config['receipt_min_threshold']:
        effective_receipt_pct = receipt_pct
        if is_overspending:
            # If overspending, reduce the receipt reimbursement percentage
            multiplier = config.get('overspending_receipt_pct_multiplier', 0.0)
            effective_receipt_pct *= multiplier
        reimbursement += receipts * effective_receipt_pct
        
    # 5. Apply bonuses based on efficiency and other sweet spots (STACKABLE)
    if (days == config['sweet_spot_combo_days'] and
            miles_per_day > config['sweet_spot_combo_min_miles_per_day'] and
            spending_per_day < config['sweet_spot_combo_max_spending_per_day']):
        reimbursement += config['sweet_spot_combo_bonus_amount']
    if (config['efficiency_bonus_min_miles_per_day'] <= miles_per_day <= config['efficiency_bonus_max_miles_per_day']):
        reimbursement += config['efficiency_bonus_amount']
    # 6. Apply interaction bonus (Kevin's theory: efficiency vs. spending)
    if spending_per_day > 0:
        interaction_bonus = (miles_per_day / spending_per_day) * interaction_factor
        reimbursement += interaction_bonus
    # 7. Apply proportional overspending penalty if applicable (from v15/v18)
    if is_overspending:
        daily_overage = spending_per_day - spending_limit
        penalty_rate = config.get('overspending_penalty_rate', 0.0)
        total_penalty = daily_overage * penalty_rate * days
        reimbursement -= total_penalty
        
    return reimbursement
