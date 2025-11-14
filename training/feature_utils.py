import pandas as pd
import numpy as np

def sliding_window_features(df, window_size=10, step=5):
    output_rows = []
    
    devices = df['device_id'].unique()
    
    for device in devices:
        device_df = df[df['device_id'] == device].reset_index(drop=True)
        
        for start in range(0, len(device_df) - window_size + 1, step):
            window = device_df.iloc[start:start+window_size]
            
            row = {
                "device_id": device,
                "start_timestamp": window['timestamp'].iloc[0]
            }
            
            # Compute features
            for col in ['temperature', 'pressure', 'vibration']:
                values = window[col].astype(float)
                
                row[f"{col}_mean"] = values.mean()
                row[f"{col}_std"] = values.std()
                row[f"{col}_max"] = values.max()
                row[f"{col}_min"] = values.min()
            
            # Label
            row["label"] = int(window["anomaly"].max())
            
            output_rows.append(row)
    
    return pd.DataFrame(output_rows)
