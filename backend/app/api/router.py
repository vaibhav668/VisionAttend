"""
Main routing coordinator linking sub-modules.
"""
from fastapi import APIRouter
from .routes import auth, students, attendance, dashboard, analytics, visitors, settings, monitoring

api_router = APIRouter()

# Register sub-routes
api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(students.router, prefix="/students", tags=["Students"])
api_router.include_router(attendance.router, prefix="/attendance", tags=["Attendance"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
api_router.include_router(visitors.router, prefix="/visitors", tags=["Unknown Visitors"])
api_router.include_router(settings.router, prefix="/settings", tags=["Settings"])
api_router.include_router(monitoring.router, prefix="/monitoring", tags=["Monitoring"])