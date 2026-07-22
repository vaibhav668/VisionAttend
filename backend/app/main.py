"""
Main application entrypoint.
Configures FastAPI routers, middleware, event lifecycles, and exception handlers.
"""
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .api.router import api_router

# Configure logger
logger = logging.getLogger("visionattend")

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Campus entry & attendance processing platform.",
    version=settings.VERSION,
    debug=settings.DEBUG
)

# Set CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # TODO: Restrict in production environment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register main API router
app.include_router(api_router, prefix="/api/v1")

@app.on_event("startup")
async def startup_event():
    logger.info("Initializing database connections...")
    # TODO: Initialize database session

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Closing active connection pools...")
    # TODO: Close connection pools

@app.get("/health", tags=["Health"])
async def health_check():
    """Basic service health validation API."""
    return {"status": "healthy", "service": settings.PROJECT_NAME, "version": settings.VERSION}
