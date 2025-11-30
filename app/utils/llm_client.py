import openai
import os
from typing import List
import json

class LLMClient:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY", "mock-api-key")
        self.use_mock = self.api_key == "mock-api-key"
    
    async def get_product_recommendations(self, recent_products: List[str]) -> str:
        if self.use_mock:
            return await self._get_mock_recommendations(recent_products)
        
        try:
            return await self._get_openai_recommendations(recent_products)
        except Exception as e:
            # Fallback to mock if OpenAI call fails
            return await self._get_mock_recommendations(recent_products)
    
    async def _get_openai_recommendations(self, recent_products: List[str]) -> str:
        prompt = self._build_recommendation_prompt(recent_products)
        
        # This would be the actual OpenAI call in production
        # For now, we'll mock it due to API key requirements
        return await self._get_mock_recommendations(recent_products)
    
    def _build_recommendation_prompt(self, recent_products: List[str]) -> str:
        products_str = ", ".join(recent_products)
        
        return f"""
        Based on the customer's recent purchases: {products_str}
        
        Please provide 3 product recommendations with the following JSON structure:
        {{
            "recommendations": [
                {{
                    "product_name": "Product Name",
                    "category": "Category Name", 
                    "reason": "Brief reason for recommendation"
                }}
            ],
            "rationale": "Overall reasoning for these recommendations"
        }}
        
        Requirements:
        - Recommendations should be relevant to the purchase history
        - Include diverse product categories
        - Provide specific, actionable reasons
        - Return valid JSON only
        """
    
    async def _get_mock_recommendations(self, recent_products: List[str]) -> str:
        # Simulate API delay
        import asyncio
        await asyncio.sleep(1)
        
        mock_response = {
            "recommendations": [
                {
                    "product_name": "Wireless Earbuds",
                    "category": "Electronics",
                    "reason": "Complementary to your recent tech purchases"
                },
                {
                    "product_name": "Phone Case",
                    "category": "Accessories", 
                    "reason": "Protection for your mobile devices"
                },
                {
                    "product_name": "Screen Cleaner Kit",
                    "category": "Maintenance",
                    "reason": "Keep your devices in perfect condition"
                }
            ],
            "rationale": "Based on your recent electronics purchases, we recommend these complementary accessories and maintenance products to enhance your experience."
        }
        
        return json.dumps(mock_response)