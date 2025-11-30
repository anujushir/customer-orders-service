# Customer Orders & Recommendations Service

A FastAPI-based backend service for managing customers, orders, and providing AI-powered product recommendations.

## 🚀 Features

- **Customer Management** - Create, read, update, and delete customers
- **Order Tracking** - Record purchases and view customer order history
- **AI-Powered Recommendations** - Get personalized product suggestions based on purchase history
- **Async API Endpoints** - High-performance asynchronous operations
- **RESTful APIs** - Clean, intuitive API design with automatic documentation
- **Comprehensive Testing** - Unit tests for all core functionality
- **Docker Support** - Containerized deployment
- **CI/CD Pipeline** - Automated testing with GitHub Actions

## 🛠️ Tech Stack

- **Python 3.11+** - Backend programming language
- **FastAPI** - Modern, fast web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Database (easily switchable to PostgreSQL/MySQL)
- **Pydantic** - Data validation and settings management
- **Docker** - Containerization
- **Pytest** - Testing framework
- **GitHub Actions** - CI/CD pipeline

## 📋 Prerequisites

- Python 3.11 or higher
- Git
- (Optional) Docker and Docker Compose

## 🏃‍♂️ Quick Start

### Local Development (Without Docker)

1. **Clone the repository**
```bash
git clone https://github.com/anujushir/customer-orders-service.git
cd customer-orders-service
```

2. **Set up virtual environment**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
uvicorn app.main:app --reload
```

5. **Access the application**
   - API: http://localhost:8000
   - Interactive Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

### Docker Deployment

1. **Build and run with Docker**
```bash
docker-compose up --build
```

2. **Or build manually**
```bash
docker build -t customer-orders-service .
docker run -p 8000:8000 customer-orders-service
```

The service will be available at http://localhost:8000

## 🧪 Running Tests

### Run all tests
```bash
pytest
```

### Run tests with coverage
```bash
pytest --cov=app --cov-report=html
```

### Run specific test files
```bash
pytest tests/test_customers.py
pytest tests/test_orders.py
pytest tests/test_recommendations.py
```

## 📚 API Endpoints

### Customers
- `POST /customers/` - Create a new customer
- `GET /customers/` - List all customers
- `GET /customers/{id}` - Get customer details
- `PUT /customers/{id}` - Update customer
- `DELETE /customers/{id}` - Delete customer

### Orders
- `POST /orders/` - Create a new order
- `GET /orders/customer/{customer_id}` - Get customer's order history

### Recommendations
- `GET /recommendations/customer/{customer_id}` - Get AI-powered product recommendations (Async)

## 🏗️ Architecture

The service follows a **layered architecture** for clear separation of concerns:

### 1. **Models Layer** (`app/models/`)
- Database models using SQLAlchemy ORM
- `Customer` and `Order` entities with proper relationships
- Database configuration and session management

### 2. **Schemas Layer** (`app/schemas/`)
- Pydantic models for request/response validation
- Input validation and serialization
- Type hints for better code quality

### 3. **Services Layer** (`app/services/`)
- Business logic and core functionality
- Customer service, order service, and recommendation service
- Separates business rules from API and database layers

### 4. **API Layer** (`app/api/`)
- FastAPI route handlers
- HTTP request/response handling
- Error handling and status codes

### 5. **Utilities** (`app/utils/`)
- LLM client for AI recommendations
- External service integrations
- Helper functions and utilities

## 🤖 AI/LLM Design

### Prompt Engineering

The AI recommendation system uses a carefully designed prompt to generate structured product suggestions:

```python
"""
Based on the customer's recent purchases: {recent_products}

Please provide 3 product recommendations with the following JSON structure:
{
    "recommendations": [
        {
            "product_name": "Product Name",
            "category": "Category Name", 
            "reason": "Brief reason for recommendation"
        }
    ],
    "rationale": "Overall reasoning for these recommendations"
}

Requirements:
- Recommendations should be relevant to the purchase history
- Include diverse product categories
- Provide specific, actionable reasons
- Return valid JSON only
"""
```

### Response Handling

1. **Primary Parsing**: Attempt to parse the LLM response as structured JSON
2. **Validation**: Ensure required fields are present and properly formatted
3. **Fallback Mechanism**: If JSON parsing fails, provide default recommendations
4. **Error Handling**: Graceful degradation when LLM service is unavailable

### Implementation Features

- **Async Operations**: Recommendations endpoint uses async/await for better performance
- **Mocked LLM**: Includes a realistic mocked implementation for testing
- **Structured Responses**: Ensures consistent API response format
- **Error Resilience**: Continues functioning even if AI service fails

## 🗄️ Database Schema

### Customers Table
- `id` (Primary Key)
- `email` (Unique)
- `first_name`
- `last_name`
- `phone`
- `address`
- `created_at`
- `updated_at`

### Orders Table
- `id` (Primary Key)
- `customer_id` (Foreign Key)
- `product_name`
- `quantity`
- `price`
- `order_date`

## 🔧 Configuration

### Environment Variables
- `DATABASE_URL` - Database connection string (default: SQLite)
- `OPENAI_API_KEY` - OpenAI API key for real LLM integration (optional)

### Default Configuration
- Database: SQLite (`customer_orders.db`)
- Port: 8000
- LLM: Mocked implementation (no API key required)

## 📦 Project Structure

```
customer-orders-service/
├── app/
│   ├── models/          # Database models
│   ├── schemas/         # Pydantic schemas
│   ├── services/        # Business logic
│   ├── api/            # Route handlers
│   └── utils/          # Utilities
├── tests/              # Test suite
├── .github/workflows/  # CI/CD pipeline
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 🚀 Production Considerations

For enterprise-level deployment, consider adding:

- **Authentication & Authorization** (JWT/OAuth)
- **Database Migrations** (Alembic)
- **Caching** (Redis)
- **Message Queue** (Celery/RQ for background processing)
- **Rate Limiting**
- **Monitoring & Logging**
- **API Versioning**
- **Database Connection Pooling**
- **Health Checks**
- **Security Headers**

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is created for educational and assessment purposes.

## 🆘 Support

For questions or issues:
1. Check the API documentation at `/docs`
2. Review the test cases for usage examples
3. Check the GitHub Issues for similar problems

