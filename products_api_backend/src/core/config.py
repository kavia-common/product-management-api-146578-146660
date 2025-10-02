"""
Application configuration utilities.

This module loads environment variables and provides configuration objects
for the application, including database settings.

Notes:
- Do not hardcode sensitive configuration. Use environment variables.
- For local development, you may use a .env file at the project root.
"""

from functools import lru_cache
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os

# Load environment variables from a .env file if present.
load_dotenv()


class AppSettings(BaseModel):
    """Application settings resolved from environment variables."""

    app_name: str = Field(default="Products API", description="The application display name.")
    app_description: str = Field(
        default=(
            "A REST API for managing products with full CRUD operations. "
            "Follows Ocean Professional style and includes rich OpenAPI docs."
        ),
        description="The application OpenAPI description text.",
    )
    app_version: str = Field(default="1.0.0", description="Version string for the API.")
    app_contact_name: str = Field(default="API Support", description="Contact name for API support.")
    app_contact_email: str = Field(default="support@example.com", description="Contact email for API support.")
    app_license_name: str = Field(default="MIT", description="License name.")

    # Database
    database_url: str = Field(
        default=os.getenv("DATABASE_URL", "sqlite:///./products.db"),
        description="SQLAlchemy database URL.",
    )

    # CORS
    cors_allow_origins: str = Field(
        default=os.getenv("CORS_ALLOW_ORIGINS", "*"), description="Comma-separated list of allowed origins."
    )
    cors_allow_methods: str = Field(default=os.getenv("CORS_ALLOW_METHODS", "*"), description="Allowed HTTP methods.")
    cors_allow_headers: str = Field(default=os.getenv("CORS_ALLOW_HEADERS", "*"), description="Allowed HTTP headers.")
    cors_allow_credentials: bool = Field(
        default=bool(int(os.getenv("CORS_ALLOW_CREDENTIALS", "1"))),
        description="Whether to allow credentials in CORS.",
    )


# PUBLIC_INTERFACE
@lru_cache()
def get_settings() -> AppSettings:
    """Return cached application settings loaded from environment variables."""
    return AppSettings()
