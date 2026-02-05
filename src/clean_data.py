import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/procurement_events.csv")
PROCESSED_PATH = Path("data/processed/cleaned_events.csv")

def clean_procurement_data():
    df = pd.read_csv(RAW_PATH)

    # Basic cleaning
    df.columns = [c.strip().lower() for c in df.columns]
    df["start_time"] = pd.to_datetime(df["start_time"], errors="coerce")
    df["end_time"] = pd.to_datetime(df["end_time"], errors="coerce")

    # Remove invalid rows
    df = df.dropna(subset=["request_id", "step", "supplier", "start_time", "end_time"])

    # Remove negative durations
    df = df[df["end_time"] >= df["start_time"]]

    # Save cleaned dataset
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)

    print(f"✅ Cleaned dataset saved to: {PROCESSED_PATH}")

if __name__ == "__main__":
    clean_procurement_data()
