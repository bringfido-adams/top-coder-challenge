# This model is v12_iter_5, an iteration on the v11_iter_4 model.
# This version is class-based and contains its own self-contained
# calculation logic, including the tracing functionality previously
# in the BaseModel.
from .base_model import BaseModel


class Model(BaseModel):
    """
    This model represents the v12_iter_5 logic, which was the version that
    led to the major "overspending bonus" breakthrough. It has been refactored
    to be self-contained with its own calculation logic, including tracing.
    It still inherits from BaseModel for potential future common utilities,
    but it no longer relies on the base class for its core reimbursement calculation.
    """

    def get_config(self):
        """
        Returns the default configuration for the v12_iter_5 model.
        These parameters are based on an analysis of the v11 tuning report.
        Specifically, the most sensitive parameters were adjusted to their
        best-performing values from that report.
        """
        return {
            # --- Duration Tiers ---
            # Trips are categorized as short, medium, or long.
            'duration_tier_medium': 4,  # Trips >= this many days are medium.
            'duration_tier_long': 7,    # Trips >= this many days are long.
            # --- Per Diem Rates (Adjusted based on v11 tuning) ---
            # Base daily reimbursement amount.
            'per_diem_short': 102.5157,
            'per_diem_medium': 140.0,
            'per_diem_long': 90.0799,
            # --- Mileage Rates (Adjusted based on v11 tuning) ---
            # Reimbursement per mile traveled.
            'mileage_rate_short': 0.6292,
            'mileage_rate_medium': 0.7000,
            'mileage_rate_long': 0.5037,
            # --- Receipt Handling (Adjusted based on v11 tuning) ---
            # Percentage of receipt amount to reimburse.
            'receipt_pct_short': 0.4,
            'receipt_pct_medium': 0.6,
            'receipt_pct_long': 0.3389,
            'receipt_min_threshold': 10.0,  # Unchanged, appears optimal.
            # --- Overspending Penalties (Adjusted based on v11 tuning) ---
            # Daily spending limits beyond which penalties apply.
            'spending_limit_short': 60.0,
            'spending_limit_medium': 100.0,
            'spending_limit_long': 105.0,
            # This was a sensitive parameter. The breakthrough tuning run discovered this should be > 1 (a bonus).
            'overspending_per_diem_multiplier': 0.7957,
            # --- Bonuses (from original hypothesis, not tuned in this version) ---
            # General efficiency bonus for miles/day in a sweet spot.
            'efficiency_bonus_amount': 100.0,
            'efficiency_bonus_min_miles_per_day': 180,
            'efficiency_bonus_max_miles_per_day': 220,
            # Specific "Sweet Spot" combo bonus (Kevin's interview).
            'sweet_spot_combo_bonus_amount': 200.0,
            'sweet_spot_combo_days': 5,
            'sweet_spot_combo_min_miles_per_day': 180,
            'sweet_spot_combo_max_spending_per_day': 100,
        }

    def calculate_reimbursement(self, days, miles, receipts, config, trace_log=None):
        """
        Calculates reimbursement with detailed step-by-step tracing.
        This implementation is based on v12_iter_5 logic, which serves as the
        stable baseline for future experiments.
        :param int days: The number of days for the trip.
        :param int miles: The number of miles traveled.
        :param float receipts: The total amount of receipts.
        :param dict config: A dictionary of parameters to control the calculation.
        :param list trace_log: An optional list to store tracing information.
        :return: The calculated reimbursement amount.
        :rtype: float
        """
        def trace(message):
            if isinstance(trace_log, list):
                trace_log.append(message)
        trace(f"Input: (d:{days}, m:{miles}, r:${receipts})")
        if days <= 0:
            trace("Trip duration is zero or negative, returning 0.0")
            return 0.0
        # Calculate derived features for use in logic
        miles_per_day = miles / days if days > 0 else 0
        spending_per_day = receipts / days if days > 0 else 0
        trace(f"Derived: miles_per_day={miles_per_day:.2f}, spending_per_day=${spending_per_day:.2f}")
        # 1. Determine trip tier and get base rates from config
        tier = None
        if 1 <= days < config['duration_tier_medium']:  # Short Trip
            tier = 'short'
            per_diem_rate = config['per_diem_short']
            mileage_rate = config['mileage_rate_short']
            receipt_pct = config['receipt_pct_short']
            spending_limit = config['spending_limit_short']
        elif config['duration_tier_medium'] <= days < config['duration_tier_long']:  # Medium Trip
            tier = 'medium'
            per_diem_rate = config['per_diem_medium']
            mileage_rate = config['mileage_rate_medium']
            receipt_pct = config['receipt_pct_medium']
            spending_limit = config['spending_limit_medium']
        else:  # Long Trip
            tier = 'long'
            per_diem_rate = config['per_diem_long']
            mileage_rate = config['mileage_rate_long']
            receipt_pct = config['receipt_pct_long']
            spending_limit = config['spending_limit_long']
        
        trace(f"Determined TIER_{tier.upper()} (days={days})")
        trace(f"  - per_diem_rate: ${per_diem_rate:.2f}")
        trace(f"  - mileage_rate: ${mileage_rate:.4f}")
        trace(f"  - receipt_pct: {receipt_pct:.2f}")
        trace(f"  - spending_limit: ${spending_limit:.2f}/day")
        # 2. Check for overspending
        is_overspending = spending_per_day > spending_limit
        original_per_diem_rate = per_diem_rate
        if is_overspending:
            multiplier = config['overspending_per_diem_multiplier']
            overspending_type = "BONUS" if multiplier > 1 else "PENALTY"
            per_diem_rate *= multiplier
            trace(f"OVERSPENDING DETECTED ({overspending_type}): spending_per_day (${spending_per_day:.2f}) > limit (${spending_limit:.2f})")
            trace(f"  - Applying overspending multiplier ({config['overspending_per_diem_multiplier']}) to per diem rate.")
            trace(f"  - New per diem rate: ${original_per_diem_rate:.2f} -> ${per_diem_rate:.2f}")
        else:
            trace("No overspending detected.")
        # 3. Calculate base reimbursement from per diem and mileage
        per_diem_component = days * per_diem_rate
        mileage_component = miles * mileage_rate
        reimbursement = per_diem_component + mileage_component
        trace("Base reimbursement calculation:")
        trace(f"  - Per Diem: {days} days * ${per_diem_rate:.2f}/day = ${per_diem_component:.2f}")
        trace(f"  - Mileage: {miles} miles * ${mileage_rate:.4f}/mile = ${mileage_component:.2f}")
        trace(f"  - Subtotal: ${reimbursement:.2f}")
        # 4. Handle receipts (only if not overspending and receipts are significant)
        if not is_overspending and receipts >= config['receipt_min_threshold']:
            receipt_component = receipts * receipt_pct
            reimbursement += receipt_component
            trace("Applying receipt reimbursement:")
            trace(f"  - Receipts (${receipts:.2f}) >= threshold (${config['receipt_min_threshold']:.2f}) and not overspending.")
            trace(f"  - Receipt reimbursement: ${receipts:.2f} * {receipt_pct:.2f} = ${receipt_component:.2f}")
            trace(f"  - Subtotal: ${reimbursement:.2f}")
        elif is_overspending:
            trace("Skipping receipt reimbursement due to overspending.")
        else:
            trace(f"Skipping receipt reimbursement: receipts (${receipts:.2f}) < threshold (${config['receipt_min_threshold']:.2f}).")
        # 5. Apply bonuses based on efficiency and other sweet spots
        bonus_applied = False
        # Kevin's "Sweet Spot Combo"
        if (days == config['sweet_spot_combo_days'] and
                miles_per_day > config['sweet_spot_combo_min_miles_per_day'] and
                spending_per_day < config['sweet_spot_combo_max_spending_per_day']):
            bonus_amount = config['sweet_spot_combo_bonus_amount']
            reimbursement += bonus_amount
            bonus_applied = True
            trace("Applying 'Sweet Spot Combo' bonus:")
            trace(f"  - Conditions met: days=={config['sweet_spot_combo_days']}, miles/day>{config['sweet_spot_combo_min_miles_per_day']}, spending/day<${config['sweet_spot_combo_max_spending_per_day']}")
            trace(f"  - Bonus amount: +${bonus_amount:.2f}")
            trace(f"  - Subtotal: ${reimbursement:.2f}")
        # Kevin's general efficiency bonus
        elif (config['efficiency_bonus_min_miles_per_day'] <= miles_per_day <= config['efficiency_bonus_max_miles_per_day']):
            bonus_amount = config['efficiency_bonus_amount']
            reimbursement += bonus_amount
            bonus_applied = True
            trace("Applying 'General Efficiency' bonus:")
            trace(f"  - Condition met: {config['efficiency_bonus_min_miles_per_day']} <= miles_per_day <= {config['efficiency_bonus_max_miles_per_day']}")
            trace(f"  - Bonus amount: +${bonus_amount:.2f}")
            trace(f"  - Subtotal: ${reimbursement:.2f}")
        
        if not bonus_applied:
            trace("No bonuses applied.")
        trace(f"Final Reimbursement: ${reimbursement:.2f}")
        return reimbursement
