# product-management-api-146578-146660

Backend: products_api_backend (FastAPI)

How to run locally:
1. cd products_api_backend
2. Optionally copy .env.example to .env and adjust settings
3. Install dependencies: pip install -r requirements.txt
4. Start server: uvicorn src.api.main:app --host 0.0.0.0 --port 3001 --reload
5. Open API docs: http://localhost:3001/docs

Features:
- Full CRUD for products: id, name, price, quantity
- SQLite persistence by default (DATABASE_URL configurable)
- Organized code: core config, db, models, schemas, repositories, api routes
- OpenAPI documentation with tags and summaries
- CORS configurable via env

Environment variables (.env):
- DATABASE_URL: SQLAlchemy URL (default sqlite:///./products.db)
- CORS_ALLOW_ORIGINS, CORS_ALLOW_METHODS, CORS_ALLOW_HEADERS, CORS_ALLOW_CREDENTIALS