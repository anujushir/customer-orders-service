# Customer Orders & Recommendations Service

A FastAPI-based backend service for managing customers, orders, and providing AI-powered product recommendations.

## Features

- **Customer Management**: Create, read, update, and delete customer records
- **Order Tracking**: Record and retrieve customer purchase history
- **AI Recommendations**: Get personalized product recommendations based on purchase history
- **Async Support**: Asynchronous API endpoints for better performance
- **Docker Support**: Containerized deployment
- **CI/CD**: Automated testing with GitHub Actions

## Architecture

The service follows a layered architecture:

- **Models**: SQLAlchemy ORM models for database entities
- **Schemas**: Pydantic models for request/response validation
- **Services**: Business logic layer
- **API**: FastAPI route handlers
- **Utils**: Utility classes (LLM client, etc.)

## AI/LLM Design

### Prompt Engineering
The recommendation system uses a carefully designed prompt that:
- Takes the customer's last 5 purchased products
- Requests structured JSON output with product names, categories, and reasons
- Includes specific formatting requirements
- Provides fallback handling for unexpected responses

### Response Handling
- Primary: Parse structured JSON response from LLM
- Fallback: Basic recommendations if JSON parsing fails
- Error Handling: Graceful degradation when LLM service is unavailable

## Quick Start

### Local Development

1. **Clone and setup**:
```bash
git clone <repository-url>
cd customer-orders-service
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt