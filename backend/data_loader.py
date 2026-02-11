import os

import pandas as pd


def _get_base_data_path() -> str:
    """
    Return absolute path to the raw Airbnb listings CSV.

    Directory layout (project root):
        backend/
        data/listings.csv
    """
    backend_dir = os.path.dirname(__file__)
    project_root = os.path.dirname(backend_dir)
    return os.path.join(project_root, "data", "listings.csv")


def _get_custom_data_path() -> str:
    """
    Path for additional manually-added listings.

    We keep user-added rows in a small CSV with a simple schema
    (price, occupancy, segment) so we don't corrupt the original file.
    """
    backend_dir = os.path.dirname(__file__)
    project_root = os.path.dirname(backend_dir)
    return os.path.join(project_root, "data", "custom_listings.csv")


def load_data():
    """
    Load and prepare Airbnb data for analytics.

    - Reads the raw `data/listings.csv` file.
    - Cleans the `price` column (removes currency symbols / commas).
    - Derives an `occupancy` rate from `availability_365`.
    - Buckets price into 5 segments: Budget, Mid, Upper-Mid, Premium, Luxury.
    - Optionally merges in extra rows from `custom_listings.csv`
      (same columns: price, occupancy, segment).
    """
    # ---- Load & clean base dataset from the raw CSV ----
    csv_path = _get_base_data_path()
    df = pd.read_csv(csv_path)

    # Clean price: remove currency symbols and commas, convert to float
    df["price"] = (
        df["price"].replace(r"[\$,]", "", regex=True).astype(float)
    )
    # Keep only sensible positive prices
    df = df[df["price"] > 0]

    # Derive occupancy rate from availability_365
    df["availability_365"] = df["availability_365"].fillna(365)
    estimated_occupancy = 365 - df["availability_365"]
    df["occupancy"] = estimated_occupancy / 365

    # Create price segment consistent with the analysis script
    bins = [0, 174, 260, 400, 740, df["price"].max()]
    labels = ["Budget", "Mid", "Upper-Mid", "Premium", "Luxury"]
    df["segment"] = pd.cut(df["price"], bins=bins, labels=labels, include_lowest=True)

    # ---- Merge in any custom/user-added listings ----
    custom_path = _get_custom_data_path()
    if os.path.exists(custom_path):
        custom_df = pd.read_csv(custom_path)
        # Ensure the expected columns exist; ignore extra ones if present
        expected_cols = ["price", "occupancy", "segment"]
        missing = [c for c in expected_cols if c not in custom_df.columns]
        if not missing:
            df = pd.concat(
                [df, custom_df[expected_cols]], ignore_index=True
            )

    # Remove rows with missing key values
    df = df.dropna(subset=["price", "occupancy", "segment"])

    return df
