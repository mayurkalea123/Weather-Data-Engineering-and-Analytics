# transform.py

import pandas as pd

def transform(df: pd.DataFrame) -> pd.DataFrame:

    # 1. Parse timestamps
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # 2. Drop rows where critical fields are null
    df = df.dropna(subset=["temperature", "humidity"])

    # 3. Fill missing precipitation with 0 (no rain = 0, not unknown)
    df["precipitation"] = df["precipitation"].fillna(0)

    # 4. Add derived columns
    df["temp_category"] = pd.cut(
        df["temperature"],
        bins=[-50, 10, 20, 30, 60],
        labels=["Cold", "Mild", "Warm", "Hot"]
    )

    df["date"]  = df["timestamp"].dt.date
    df["hour"]  = df["timestamp"].dt.hour
    df["month"] = df["timestamp"].dt.month

    # 5. Round numeric columns
    df["temperature"]   = df["temperature"].round(2)
    df["wind_speed"]    = df["wind_speed"].round(2)
    df["precipitation"] = df["precipitation"].round(2)

    # 6. Remove duplicates
    df = df.drop_duplicates(subset=["city", "timestamp"])

    print(f"Transformed: {len(df)} clean records.")
    return df

if __name__ == "__main__":
    from extract import extract_all_cities
    raw = extract_all_cities()
    clean = transform(raw)
    print(clean.dtypes)
    print(clean.head())