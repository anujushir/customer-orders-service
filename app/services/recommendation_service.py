from sqlalchemy.orm import Session
from typing import List
import json
import asyncio
from app.schemas.recommendation import RecommendationResponse, ProductRecommendation
from app.utils.llm_client import LLMClient
from app.services.order_service import OrderService

class RecommendationService:
    def __init__(self):
        self.llm_client = LLMClient()
    
    async def get_recommendations(self, db: Session, customer_id: int) -> RecommendationResponse:
        # Get recent products
        recent_products = OrderService.get_customer_recent_products(db, customer_id, limit=5)
        
        if not recent_products:
            raise ValueError("No purchase history found for customer")
        
        # Get AI recommendations
        recommendations_data = await self.llm_client.get_product_recommendations(recent_products)
        
        # Parse and structure the response
        return self._parse_recommendations(customer_id, recommendations_data)
    
    def _parse_recommendations(self, customer_id: int, llm_response: str) -> RecommendationResponse:
        try:
            # Try to parse JSON response
            data = json.loads(llm_response)
            
            recommendations = [
                ProductRecommendation(
                    product_name=rec["product_name"],
                    category=rec["category"],
                    reason=rec["reason"]
                ) for rec in data.get("recommendations", [])
            ]
            
            return RecommendationResponse(
                customer_id=customer_id,
                recommendations=recommendations,
                rationale=data.get("rationale", "Based on your recent purchases")
            )
            
        except json.JSONDecodeError:
            # Fallback parsing for unexpected response format
            return self._handle_unexpected_response(customer_id, llm_response)
    
    def _handle_unexpected_response(self, customer_id: int, raw_response: str) -> RecommendationResponse:
        # Basic fallback recommendations
        fallback_recommendations = [
            ProductRecommendation(
                product_name="Premium Accessory Kit",
                category="Accessories",
                reason="Popular complementary product"
            )
        ]
        
        return RecommendationResponse(
            customer_id=customer_id,
            recommendations=fallback_recommendations,
            rationale="Recommendations based on general customer preferences"
        )