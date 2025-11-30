from fastapi import FastAPI
from app.models.database import Base, engine
from app.api import customers, orders, recommendations

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Customer Orders & Recommendations API",
    description="A mini backend service for managing customers, orders, and AI-powered recommendations",
    version="1.0.0"
)

# Include routers
app.include_router(customers.router)
app.include_router(orders.router)
app.include_router(recommendations.router)

@app.get("/")
async def root():
    return {"message": "Customer Orders & Recommendations API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}