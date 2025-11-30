from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.schemas.recommendation import RecommendationResponse
from app.services.recommendation_service import RecommendationService
from app.services.customer_service import CustomerService

router = APIRouter(prefix="/recommendations", tags=["recommendations"])

@router.get("/customer/{customer_id}", response_model=RecommendationResponse)
async def get_customer_recommendations(customer_id: int, db: Session = Depends(get_db)):
    # Verify customer exists
    customer = CustomerService.get_customer(db, customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )
    
    recommendation_service = RecommendationService()
    
    try:
        recommendations = await recommendation_service.get_recommendations(db, customer_id)
        return recommendations
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error generating recommendations"
        )