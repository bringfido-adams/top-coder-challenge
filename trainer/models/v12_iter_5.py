# This model is v12_iter_5, an iteration on the v11_iter_4 model.
# This version is refactored to be class-based and inherit from BaseModel
# to incorporate calculation tracing.
from .base_model import BaseModel


class Model(BaseModel):
    """
    This model represents the v12_iter_5 logic, which was the version that
    led to the major "overspending bonus" breakthrough. It is refactored
    to use the common BaseModel structure. By inheriting from BaseModel, it now
    uses the centralized `calculate_reimbursement` method, which includes
    detailed tracing capabilities.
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
