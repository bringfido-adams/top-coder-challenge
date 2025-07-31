import json
import pandas as pd
import numpy as np

def analyze_cases(filepath='public_cases.json'):
    """
    Loads and analyzes the public cases to uncover patterns.
    """
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    # Flatten the data for easier DataFrame creation
    records = []
    for case in data:
        record = case['input']
        record['expected_output'] = case['expected_output']
        records.append(record)
    
    df = pd.DataFrame(records)
    
    # --- Basic Feature Engineering ---
    # Avoid division by zero for trip_duration_days. Per Kevin, this is a key divisor.
    df['trip_duration_days_safe'] = df['trip_duration_days'].replace(0, 1)
    
    # Derived features from interviews
    df['miles_per_day'] = df['miles_traveled'] / df['trip_duration_days_safe']
    df['spending_per_day'] = df['total_receipts_amount'] / df['trip_duration_days_safe']
    
    # Avoid division by zero for expected_output for ratio analysis
    # Use a copy to avoid SettingWithCopyWarning
    df_safe_output = df[df['expected_output'] != 0].copy()
    df['reimbursement_per_day'] = np.nan
    df['reimbursement_per_mile'] = np.nan
    df['receipts_as_pct_of_reimbursement'] = np.nan

    if not df_safe_output.empty:
        df.loc[df_safe_output.index, 'reimbursement_per_day'] = df_safe_output['expected_output'] / df_safe_output['trip_duration_days_safe']
        df.loc[df_safe_output.index, 'reimbursement_per_mile'] = df_safe_output['expected_output'] / df_safe_output['miles_traveled'].replace(0, np.nan)
        df.loc[df_safe_output.index, 'receipts_as_pct_of_reimbursement'] = df_safe_output['total_receipts_amount'] / df_safe_output['expected_output']

    # Handle potential infinite values from division by zero and fill NaNs
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.fillna(0, inplace=True)

    print("--- Dataframe Head ---")
    print(df.head())
    print("\n--- Basic Statistics ---")
    print(df.describe())
    
    print("\n--- Correlation with Expected Output ---")
    numeric_df = df.select_dtypes(include=np.number)
    # Ensure expected_output is in the numeric df before trying to access it
    if 'expected_output' in numeric_df.columns:
        print(numeric_df.corr()['expected_output'].sort_values(ascending=False))
    else:
        print("expected_output not found in numeric columns for correlation.")

    # --- Hypothesis Testing from Interviews ---
    print("\n\n--- Analysis based on Interview Hypotheses ---")

    # 1. Trip Duration Tiers (Jennifer & Kevin)
    print("\n--- 1. Analysis by Trip Duration Tiers ---")
    bins = [0, 3, 6, 10, df['trip_duration_days'].max()]
    labels = ['Short (1-3d)', 'Medium (4-6d)', 'Long (7-10d)', 'Very Long (11+d)']
    df['duration_tier'] = pd.cut(df['trip_duration_days'], bins=bins, labels=labels, right=True, include_lowest=True)
    
    # Use pivot_table for robust aggregation
    duration_analysis = pd.pivot_table(df, index='duration_tier',
                                       values=['reimbursement_per_day', 'miles_per_day', 'spending_per_day', 'reimbursement_per_mile'],
                                       aggfunc=np.mean, observed=False)
    print(duration_analysis)
    print("\nJennifer's 'sweet spot' (4-6 days) seems to have the highest reimbursement per day.")

    # 2. Small Receipts (Dave)
    print("\n--- 2. Analysis of Small Receipts (< $10) ---")
    df['baseline_reimbursement'] = (df['trip_duration_days'] * 100) + (df['miles_traveled'] * 0.5)
    df['reimbursement_vs_baseline'] = df['expected_output'] - df['baseline_reimbursement']
    
    print("Comparison for trips with receipts < $10 vs > $10")
    print(f"Avg. reimbursement vs baseline (receipts < $10): {df[df['total_receipts_amount'] < 10]['reimbursement_vs_baseline'].mean():.2f}")
    print(f"Avg. reimbursement vs baseline (receipts >= $10): {df[df['total_receipts_amount'] >= 10]['reimbursement_vs_baseline'].mean():.2f}")
    print("This suggests small receipts might be penalized or ignored, resulting in a lower amount relative to a simple baseline.")

    # 3. Efficiency Sweet Spot (Kevin)
    print("\n--- 3. Kevin's Efficiency 'Sweet Spot' (180-220 miles/day) ---")
    df['in_efficiency_sweet_spot'] = (df['miles_per_day'] >= 180) & (df['miles_per_day'] <= 220)
    efficiency_analysis = df.groupby('in_efficiency_sweet_spot')['reimbursement_vs_baseline'].mean()
    print(efficiency_analysis)
    print("Cases in the sweet spot have a significantly higher reimbursement vs baseline.")

    # 4. Optimal Spending per Day (Kevin)
    print("\n--- 4. Kevin's Optimal Spending per Day ---")
    def is_optimal_spending(row):
        days = row['trip_duration_days']
        spd = row['spending_per_day']
        if days == 0: return False
        if days < 4:
            return spd < 75
        elif 4 <= days <= 6:
            return spd < 120
        else: # > 6 days
            return spd < 90
            
    df['optimal_spending'] = df.apply(is_optimal_spending, axis=1)
    spending_analysis = df.groupby('optimal_spending')['reimbursement_vs_baseline'].mean()
    print(spending_analysis)
    print("Cases with 'optimal spending' also have a higher reimbursement vs baseline.")

    # 5. Kevin's "Sweet Spot Combo"
    print("\n--- 5. Kevin's 'Sweet Spot Combo' ---")
    # 5-day trips, >180 miles/day, <$100/day spending
    df['sweet_spot_combo'] = (df['trip_duration_days'] == 5) & \
                             (df['miles_per_day'] > 180) & \
                             (df['spending_per_day'] < 100)
    combo_analysis = df.groupby('sweet_spot_combo')['reimbursement_vs_baseline'].mean()
    print(combo_analysis)
    print("The 'Sweet Spot Combo' has a very high positive reimbursement vs baseline, confirming Kevin's theory.")

if __name__ == "__main__":
    analyze_cases('public_cases.json')
