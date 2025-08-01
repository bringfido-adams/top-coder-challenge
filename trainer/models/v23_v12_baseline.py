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
    By inheriting from BaseModel, it uses the centralized `calculate_reimbursement`
    method, which includes detailed tracing capabilities. This avoids code duplication.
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
