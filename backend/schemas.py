from pydantic import BaseModel
from typing import Dict

class SummaryResponse(BaseModel):
    avg_price: float
    avg_occupancy: float
    avg_revenue: float
    total_listings: int


class RevenueBySegmentResponse(BaseModel):
    revenue_by_segment: Dict[str, float]
