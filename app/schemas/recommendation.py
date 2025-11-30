from pydantic import BaseModel
from typing import List

class ProductRecommendation(BaseModel):
    product_name: str
    category: str
    reason: str

class RecommendationResponse(BaseModel):
    customer_id: int
    recommendations: List[ProductRecommendation]
    rationale: str