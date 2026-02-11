import os

import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from data_loader import load_data, _get_custom_data_path
from metrics import summary_metrics, revenue_by_segment, best_segment


app = FastAPI(title="Airbnb Analytics API")

app.add_middleware(
    CORSMiddleware,
    # Allow Vite dev server on common ports (5173, 5174, etc.)
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data initially
df = load_data()

# ----------- EXISTING GET APIs -----------

@app.get("/summary")
def get_summary():
    return summary_metrics(df)

@app.get("/revenue-by-segment")
def get_revenue_segment():
    return revenue_by_segment(df)

@app.get("/best-segment")
def get_best_segment():
    return best_segment(df)

# ----------- NEW: GET ALL LISTINGS (FOR TABLE) -----------

@app.get("/listings")
def get_all_listings():
    """
    Returns all listings as a list of records
    for frontend table display.
    """
    return df.to_dict(orient="records")

# ----------- EXISTING POST API -----------

class ListingInput(BaseModel):
    price: float
    occupancy: float
    segment: str


@app.post("/add-listing")
def add_listing(listing: ListingInput):
    global df

    new_row = {
        "price": listing.price,
        "occupancy": listing.occupancy,
        "segment": listing.segment,
    }

    # Persist user-added listings in a dedicated, simple CSV so that
    # we never corrupt the original raw Airbnb export.
    csv_path = _get_custom_data_path()
    file_exists = os.path.exists(csv_path)

    pd.DataFrame([new_row]).to_csv(
        csv_path,
        mode="a",
        header=not file_exists,  # write header only for new file
        index=False,
    )

    # Reload dataframe so analytics update
    df = load_data()

    return {"message": "Listing added successfully"}
