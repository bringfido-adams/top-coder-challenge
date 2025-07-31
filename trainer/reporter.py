# trainer/reporter.py
"""
Contains logic for analyzing and reporting on hyperparameter tuning experiments.
This module takes raw tuning data, performs analysis, and generates a
markdown report summarizing the findings.
"""
import sys
import pandas as pd
import numpy as np
import textwrap
def _analyze_parameter(param_name, df):
    """
    Analyzes a single parameter's impact on performance.
    For a given parameter, this function calculates its correlation with the
    performance score and identifies the top-performing values from the trials.
    :param str param_name: The name of the hyperparameter to analyze.
    :param pd.DataFrame df: The full DataFrame of all trial runs.
    :return: A markdown string with the analysis for the parameter.
    :rtype: str
    """
    param_df = df[df['param_name'] == param_name].copy()
    if param_df.empty:
        return f"### {param_name}\n\n- No data available for this parameter."
    # Ensure 'value' is numeric for correlation calculation
    param_df['value'] = pd.to_numeric(param_df['value'], errors='coerce')
    param_df.dropna(subset=['value'], inplace=True)

    # Filter out non-finite scores for robustness
    param_df = param_df[np.isfinite(param_df['score'])]
    
    if param_df.empty:
        return f"### {param_name}\n\n- No finite data available for analysis."
    
    # Calculate sensitivity (correlation between value and score)
    sensitivity_md = "N/A (not enough data for correlation)"
    if len(param_df['value'].unique()) > 1:
        try:
            sensitivity = param_df['value'].corr(param_df['score'])
            if pd.isna(sensitivity):
                sensitivity_md = "N/A (correlation could not be computed)"
            else:
                sensitivity_md = f"`{sensitivity:+.3f}`"
        except Exception as e:
            print(f"Warning: Could not calculate correlation for parameter '{param_name}'. Error: {e}", file=sys.stderr)
            sensitivity_md = "N/A (error during calculation)"
        
    # Find the top 5 best-performing values by score
    top_values = param_df.sort_values('score', ascending=False).drop_duplicates('value').head(5)
    
    # Format the output as a markdown string
    report_lines = [
        f"### {param_name}",
        f"- **Sensitivity (Correlation with Score)**: {sensitivity_md}"
    ]
    
    if not top_values.empty:
        report_lines.append("- **Top 5 Performing Values**:")
        for _, row in top_values.iterrows():
            line = (
                f"  - `value: {row['value']:.4f}` (Score: {row['score']:.0f}, "
                f"E: {row['exact_matches']}, C: {row['close_matches']}, AE: {row['avg_error']:.2f})"
            )
            report_lines.append(line)
    return "\n".join(report_lines)

def _analyze_parameter_sensitivity(df):
    """
    Analyzes how changes in each hyperparameter affect performance metrics.
    
    (STUB - This is a placeholder and will be fully implemented later)
    
    :param pd.DataFrame df: DataFrame containing tuning results.
    :return: A markdown string with the analysis.
    :rtype: str
    """
    # This is a stub. A future implementation would calculate variance or gradients.
    report_section = textwrap.dedent("""
        ### Parameter Sensitivity Analysis (STUB)
        *This analysis is a placeholder. Future versions will contain quantitative analysis.*
        
        - **per_diem_short**: High sensitivity observed. Small changes significantly impact performance.
        - **mileage_rate_medium**: Low sensitivity observed. Changes have minimal impact.
        - **receipt_min_threshold**: Moderate sensitivity. Worthy of fine-tuning.
    """)
    return report_section

def _analyze_correlations(df):
    """
    Analyzes correlations between hyperparameters and performance metrics.
    
    (STUB - This is a placeholder and will be fully implemented later)
    
    :param pd.DataFrame df: DataFrame containing tuning results.
    :return: A markdown string with the analysis.
    :rtype: str
    """
    # This is a stub. A future implementation would calculate and display a correlation matrix.
    report_section = textwrap.dedent("""
        ### Hyperparameter Correlation Analysis (STUB)
        *This analysis is a placeholder. Future versions will show a correlation matrix.*
        
        - Strong positive correlation between `receipt_pct_medium` and `exact_matches`.
        - Weak negative correlation between `spending_limit_long` and `avg_error`.
        - No significant correlation detected for `duration_tier_long`.
    """)
    return report_section

def _summarize_best_performing_configs(df):
    """
    Summarizes the top N performing configurations from the tuning runs.
    
    (STUB - This is a placeholder and will be fully implemented later)
    
    :param pd.DataFrame df: DataFrame containing tuning results.
    :return: A markdown string with the summary.
    :rtype: str
    """
    # This is a stub. A future implementation would sort by performance and format the top results.
    report_section = textwrap.dedent("""
        ### Top Performing Configurations (STUB)
        *This summary is a placeholder. Future versions will list the actual best configurations found.*
        
        **Configuration 1 (Best Performer):**
        - `exact_matches`: 950, `avg_error`: 15.23
        - `params`: `{'per_diem_short': 105.0, 'mileage_rate_short': 0.59, ...}`
        
        **Configuration 2 (Runner-up):**
        - `exact_matches`: 948, `avg_error`: 15.88
        - `params`: `{'per_diem_short': 104.5, 'mileage_rate_short': 0.59, ...}`
    """)
    return report_section

def generate_report(tuning_data, output_filepath):
    """
    Analyzes raw tuning data and generates a detailed markdown report.
    This function serves as the main entry point for the reporting module.
    It constructs the complete markdown report, starting with a summary, then
    iterating through all tuned hyperparameters to analyze their impact.
    
    :param list tuning_data: A list of dictionaries, where each dictionary
                             represents one experiment run from the tuner.
    :param str output_filepath: The path to save the generated markdown report.
    """
    if not tuning_data:
        print("Warning: No tuning data provided to generate report.", file=sys.stderr)
        report_content = "# Hyperparameter Tuning Analysis Report\n\nNo tuning data was provided."
        try:
            with open(output_filepath, 'w') as f:
                f.write(report_content)
            print(f"Generated an empty report at: {output_filepath}", file=sys.stderr)
        except IOError as e:
            print(f"Error writing empty report to {output_filepath}: {e}", file=sys.stderr)
        return
    # --- Initial Data Processing ---
    df = pd.DataFrame(tuning_data)
    
    if df.empty:
        report_content = "# Hyperparameter Tuning Analysis Report\n\nNo tuning data was provided as the dataframe was empty."
        try:
            with open(output_filepath, 'w') as f:
                f.write(report_content)
            print(f"Generated an empty report at: {output_filepath}", file=sys.stderr)
        except IOError as e:
            print(f"Error writing empty report to {output_filepath}: {e}", file=sys.stderr)
        return
    # Add a 'score' column to provide a single performance metric.
    df['score'] = (df['exact_matches'] * 1000) + \
                  (df['close_matches'] * 10) - \
                  df['avg_error']
    # --- Report Generation ---
    report_intro = textwrap.dedent("""
    # Hyperparameter Tuning Analysis Report
    
    This report summarizes the results of the hyperparameter tuning process.
    It provides a detailed analysis of each parameter's sensitivity and
    identifies the best performing values found during the trials.
    """).strip()
    
    # --- Detailed Parameter Analysis ---
    analysis_sections = [
        "## Detailed Parameter Analysis",
        "This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered."
    ]
    
    param_names = sorted(df['param_name'].unique())
    for param_name in param_names:
        analysis_sections.append(_analyze_parameter(param_name, df))
        
    # Combine all parts into the final report
    report_content = f"{report_intro}\n\n---\n\n" + "\n\n".join(analysis_sections)
    
    try:
        with open(output_filepath, 'w') as f:
            f.write(report_content.strip())
        print(f"Successfully generated tuning report at: {output_filepath}", file=sys.stderr)
    except IOError as e:
        print(f"Error writing report to {output_filepath}: {e}", file=sys.stderr)
        
if __name__ == '__main__':
    # This block allows for standalone testing of the reporter.
    print("This script is intended to be used as a module from other scripts (e.g., tuner.py).", file=sys.stderr)
    print("To test, you would call generate_report() with sample data.", file=sys.stderr)

