import pandas as pd
import numpy as np
import datetime
import os

# --- CONFIGURATION ---
INPUT_FILE = 'bank.csv'  # Ensure you download this from Kaggle
OUTPUT_CLEAN = 'bank_marketing_clean.csv'
OUTPUT_LOG = 'dq_audit_log.csv'

class MarketingPipeline:
    def __init__(self, input_path):
        self.input_path = input_path
        self.df = None
        self.audit_logs = []

    def log_quality_issue(self, rule_name, status, count, impact):
        """Records data quality metrics for the final Audit Report."""
        self.audit_logs.append({
            'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'rule_checked': rule_name,
            'status': status,
            'affected_rows': count,
            'business_impact': impact
        })

    def extract(self):
        print(f"[{datetime.datetime.now()}] Step 1: Extracting data from {self.input_path}...")
        if not os.path.exists(self.input_path):
            raise FileNotFoundError(f"Missing {self.input_path}. Please download the Bank Marketing dataset.")
        self.df = pd.read_csv(self.input_path)
        return self.df

    def transform_and_audit(self):
        print(f"[{datetime.datetime.now()}] Step 2: Running Transformation & DQ Audit...")
        
        # --- DQ RULE 1: Age Validation (18 - 100) ---
        invalid_age_mask = (self.df['age'] < 18) | (self.df['age'] > 100)
        invalid_age_count = invalid_age_mask.sum()
        if invalid_age_count > 0:
            self.log_quality_issue('Age Range Check', 'FAILED', invalid_age_count, 'Filtered out non-target demographic')
            self.df = self.df[~invalid_age_mask]
        else:
            self.log_quality_issue('Age Range Check', 'PASSED', 0, 'No action required')

        # --- DQ RULE 2: Handling Missing Categorical Values ---
        # In this dataset, 'unknown' is often used instead of NULL.
        unknown_jobs = (self.df['job'] == 'unknown').sum()
        if unknown_jobs > 0:
            self.log_quality_issue('Job Completeness', 'WARNING', unknown_jobs, 'Data present but unclassified')
            # Standardizing: Ensure 'unknown' is handled consistently
            self.df['job'] = self.df['job'].replace('unknown', 'other')

        # --- DQ RULE 3: Outlier Detection (Campaign Duration) ---
        # Extreme durations can skew conversion analysis
        duration_threshold = self.df['duration'].quantile(0.99)
        outliers = (self.df['duration'] > duration_threshold).sum()
        self.log_quality_issue('Duration Outlier Check', 'INFO', outliers, f'Capped extreme durations at {duration_threshold:.0f}s')
        self.df.loc[self.df['duration'] > duration_threshold, 'duration'] = duration_threshold

        # Feature Engineering: Target Segment Flag
        self.df['is_high_value_segment'] = self.df['job'].isin(['student', 'retired']).astype(int)

        return self.df

    def load(self):
        print(f"[{datetime.datetime.now()}] Step 3: Loading cleaned data and Audit Logs...")
        # Export cleaned data for Dremio/SQL analysis
        self.df.to_csv(OUTPUT_CLEAN, index=False)
        
        # Export Audit Log for Governance reporting
        log_df = pd.DataFrame(self.audit_logs)
        log_df.to_csv(OUTPUT_LOG, index=False)
        
        print(f"--- Pipeline Execution Summary ---")
        print(f"Cleaned Data Saved to: {OUTPUT_CLEAN}")
        print(f"Audit Report Saved to: {OUTPUT_LOG}")

if __name__ == "__main__":
    pipeline = MarketingPipeline(INPUT_FILE)
    try:
        pipeline.extract()
        pipeline.transform_and_audit()
        pipeline.load()
    except Exception as e:
        print(f"Pipeline Failed: {e}")