from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ..core.config import get_settings
from ..db.database import Base, engine
from .routes_products import router as products_router
from fastapi.openapi.utils import get_openapi

settings = get_settings()

# Initialize FastAPI app with metadata following "Ocean Professional" theme
app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
    contact={"name": settings.app_contact_name, "email": settings.app_contact_email},
    license_info={"name": settings.app_license_name},
    openapi_tags=[
        {"name": "Health", "description": "Service health and diagnostics."},
        {"name": "Products", "description": "Operations for managing product resources."},
    ],
)

# Apply CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_allow_origins.split(",") if o.strip()],
    allow_credentials=settings.cors_allow_credentials,
    allow_methods=[m.strip() for m in settings.cors_allow_methods.split(",") if m.strip()],
    allow_headers=[h.strip() for h in settings.cors_allow_headers.split(",") if h.strip()],
)

# Create database tables at startup for rapid prototyping
Base.metadata.create_all(bind=engine)


@app.get("/", tags=["Health"], summary="Health Check")
def health_check():
    """
    Health check endpoint.

    Returns:
        JSON message indicating service health.
    """
    return {"message": "Healthy"}


# Mount product routes
app.include_router(products_router)


def custom_openapi():
    """
    Customize the OpenAPI schema to include minor branding cues (non-functional).
    """
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=settings.app_name,
        version=settings.app_version,
        description=settings.app_description,
        routes=app.routes,
    )
    # Add a subtle theme hint in the OpenAPI info extensions.
    openapi_schema.setdefault("info", {}).setdefault("x-theme", "Ocean Professional")
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
