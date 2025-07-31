# This model is v16_iter_9, an iteration on v15_iter_8.
# It introduces a softer penalty for overspending on receipts, replacing
# the previous all-or-nothing approach with a configurable multiplier.
def get_config():
    """
    Returns the default configuration for the v16_iter_9 model.
    This model introduces a 'gentle slope' for receipt reimbursement when
    overspending. Instead of nullifying receipt reimbursement, it is
    multiplied by a new factor.
    """
    return {
        # --- Duration Tiers ---
        # Trips are categorized as short, medium, or long.
        'duration_tier_medium': 4,  # Trips >= this many days are medium.
        'duration_tier_long': 7,    # Trips >= this many days are long.
        # --- Per Diem Rates (Copied from v15) ---
        # Base daily reimbursement amount.
        'per_diem_short': 102.5157,
        'per_diem_medium': 140.0,
        'per_diem_long': 90.0799,
        # --- Mileage Rates (Copied from v15) ---
        # Reimbursement per mile traveled.
        'mileage_rate_short': 0.6292,
        'mileage_rate_medium': 0.7000,
        'mileage_rate_long': 0.5037,
        # --- Receipt Handling (Copied from v15) ---
        # Percentage of receipt amount to reimburse.
        'receipt_pct_short': 0.4,
        'receipt_pct_medium': 0.6,
        'receipt_pct_long': 0.3389,
        'receipt_min_threshold': 10.0,  # Unchanged, appears optimal.
        # --- Overspending Penalties ---
        # Daily spending limits beyond which penalties apply.
        'spending_limit_short': 60.0,
        'spending_limit_medium': 100.0,
        'spending_limit_long': 105.0,
        # Proportional penalty rate for dollars overspent per day.
        'overspending_penalty_rate': 0.5,
        # NEW: Multiplier for receipt reimbursement when overspending.
        'overspending_receipt_pct_multiplier': 0.5, # To be tuned.
        # --- Bonuses (Copied from v15) ---
        'efficiency_bonus_short': 100.0,
        'efficiency_bonus_medium': 100.0,
        'efficiency_bonus_long': 100.0,
        'efficiency_bonus_min_miles_per_day': 180,
        'efficiency_bonus_max_miles_per_day': 220,
        # Specific "Sweet Spot" combo bonus (Kevin's interview).
        'sweet_spot_combo_bonus_amount': 200.0,
        'sweet_spot_combo_days': 5,
        'sweet_spot_combo_min_miles_per_day': 180,
        'sweet_spot_combo_max_spending_per_day': 100,
        # --- Interaction Term (from v15) ---
        # Based on Kevin's interview: rewards high miles/day vs. low spending/day
        'efficiency_spending_interaction_factor': 0.1, # To be tuned
    }
def calculate_reimbursement(days, miles, receipts, config):
    """
    Calculates reimbursement using a flexible configuration dictionary.
    This model evolves v15 by applying a soft penalty to receipt reimbursement
    during overspending, instead of completely nullifying it.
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
    # 2. Calculate base reimbursement from per diem and mileage
    reimbursement = (days * per_diem_rate) + (miles * mileage_rate)
    
    # 3. Check for overspending
    is_overspending = spending_per_day > spending_limit
    
    # 4. Handle receipts, applying a penalty if overspending (NEW LOGIC)
    if receipts >= config['receipt_min_threshold']:
        effective_receipt_pct = receipt_pct
        if is_overspending:
            # If overspending, reduce the receipt reimbursement percentage
            multiplier = config.get('overspending_receipt_pct_multiplier', 0.0)
            effective_receipt_pct *= multiplier
        reimbursement += receipts * effective_receipt_pct
        
    # 5. Apply bonuses based on efficiency and other sweet spots
    if (days == config['sweet_spot_combo_days'] and
            miles_per_day > config['sweet_spot_combo_min_miles_per_day'] and
            spending_per_day < config['sweet_spot_combo_max_spending_per_day']):
        reimbursement += config['sweet_spot_combo_bonus_amount']
    elif (config['efficiency_bonus_min_miles_per_day'] <= miles_per_day <= config['efficiency_bonus_max_miles_per_day']):
        reimbursement += efficiency_bonus
        
    # 6. Apply interaction bonus (Kevin's theory: efficiency vs. spending)
    if spending_per_day > 0:
        interaction_bonus = (miles_per_day / spending_per_day) * config.get('efficiency_spending_interaction_factor', 0.0)
        reimbursement += interaction_bonus
        
    # 7. Apply proportional overspending penalty if applicable (from v15)
    if is_overspending:
        daily_overage = spending_per_day - spending_limit
        penalty_rate = config.get('overspending_penalty_rate', 0.0)
        total_penalty = daily_overage * penalty_rate * days
        reimbursement -= total_penalty
        
    return reimbursement
