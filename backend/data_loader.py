import pandas as pd
import os

def load_data():
    # Absolute path so it works no matter where uvicorn is run from
    base_dir = os.path.dirname(__file__)
    csv_path = os.path.join(base_dir, "data", "listings.csv")

    df = pd.read_csv(csv_path)

    # Ensure numeric columns
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["occupancy"] = pd.to_numeric(df["occupancy"], errors="coerce")

    # Create segment dynamically (do NOT trust CSV segment)
    df["segment"] = pd.cut(
        df["price"],
        bins=[0, 1000, 3000, 6000, float("inf")],
        labels=["Budget", "Mid", "Premium", "Luxury"],
    )

    # Remove bad rows
    df = df.dropna()

    return df
