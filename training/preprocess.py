import os
import pandas as pd
from feature_utils import sliding_window_features

# Fix: Always resolve paths correctly
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW_DIR = os.path.join(ROOT_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(ROOT_DIR, "data", "processed")

os.makedirs(PROCESSED_DIR, exist_ok=True)

def load_raw_data():
    csv_files = [f for f in os.listdir(RAW_DIR) if f.endswith(".csv")]
    if not csv_files:
        raise FileNotFoundError("No raw data found in data/raw/")
    
    all_data = []
    for file in csv_files:
        df = pd.read_csv(os.path.join(RAW_DIR, file))
        all_data.append(df)
    
    full_df = pd.concat(all_data, ignore_index=True)
    full_df['timestamp'] = pd.to_datetime(full_df['timestamp'])
    return full_df.sort_values("timestamp")

def main():
    df = load_raw_data()
    
    features_df = sliding_window_features(df)
    
    # Save processed dataset
    processed_path = os.path.join(PROCESSED_DIR, "current_window.csv")
    features_df.to_csv(processed_path, index=False)
    
    print(f"[OK] Processed data saved to → {processed_path}")

if __name__ == "__main__":
    main()
