def summary_metrics(df):
    return {
        "avg_price": round(df["price"].mean(), 2),
        "avg_occupancy": round(df["occupancy"].mean(), 2),
        "avg_revenue": round((df["price"] * df["occupancy"]).mean(), 2),
        "total_listings": len(df),
    }


def revenue_by_segment(df):
    df = df.copy()
    df["revenue"] = df["price"] * df["occupancy"]

    return (
        df.groupby("segment")["revenue"]
        .mean()
        .round(2)
        .to_dict()
    )


def best_segment(df):
    revenue = revenue_by_segment(df)
    return max(revenue, key=revenue.get)
