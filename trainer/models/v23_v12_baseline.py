# trainer/models/v23_v12_baseline.py
# This model establishes a stable baseline based on the breakthrough v12_iter_5 run.
# Its purpose is to hardcode the successful "overspending bonus" logic to be used
# as a stable benchmark for regression testing in future experiments.
from .base_model import BaseModel
class Model(BaseModel):
    """
    This model is a non-configurable, hardcoded baseline. It uses the exact
    parameter set from the v12_iter_5 tuning run that discovered the "overspending bonus"
    (where overspending_per_diem_multiplier > 1), which resulted in a significant
    drop in average error to ~$336.

    It contains its own `calculate_reimbursement` method, copied from the BaseModel,
    to ensure its logic is self-contained and stable against any changes in the base class.
    """
    def get_config(self):
        """
        Returns the hardcoded configuration from the breakthrough v12_iter_5 run.
        This configuration is not meant to be tuned further; it serves as a
        stable, high-performing baseline for all future model comparisons.
        """
        return {
            "duration_tier_medium": 4,
            "duration_tier_long": 7,
            "per_diem_short": 122.76279531275246,
            "per_diem_medium": 133.42397468872082,
            "per_diem_long": 97.91891422293882,
            "mileage_rate_short": 0.8018080931548895,
            "mileage_rate_medium": 0.7535602508894108,
            "mileage_rate_long": 0.5756826927301997,
            "receipt_pct_short": 0.4632467710284274,
            "receipt_pct_medium": 0.7306204001890799,
            "receipt_pct_long": 0.27973485535840653,
            "receipt_min_threshold": 10.90409253462241,
            "spending_limit_short": 61.3649774102782,
            "spending_limit_medium": 91.61515539375765,
            "spending_limit_long": 124.14584742252819,
            "overspending_per_diem_multiplier": 1.1045272992238364,
            "efficiency_bonus_amount": 100,
            "efficiency_bonus_min_miles_per_day": 180,
            "efficiency_bonus_max_miles_per_day": 220,
            "sweet_spot_combo_bonus_amount": 200,
            "sweet_spot_combo_days": 5,
            "sweet_spot_combo_min_miles_per_day": 180,
            "sweet_spot_combo_max_spending_per_day": 100
        }

    def calculate_reimbursement(self, days, miles, receipts, config, trace_log=None):
        """
        Calculates reimbursement with detailed step-by-step tracing.
        This implementation is based on v12_iter_5 logic, which serves as the
        stable baseline for future experiments.
        Subclasses can override this method to implement different logic.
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
