"""
API Endpoint definitions for Auth management.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ...database.session import get_db_session
from app.schemas.auth import LoginRequest, LoginResponse, UserResponse
from app.services import auth_service
router = APIRouter()

# TODO: Define Clean Architecture routes calling services layer
# Example:
# @router.get("/")
# def read_items(db: Session = Depends(get_db_session)):
#     pass




@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest):
    return auth_service.login()

@router.post("/logout")
def logout():
    return auth_service.logout()

@router.get("/me", response_model=UserResponse)
def read_current_user():
    return auth_service.get_current_user()

@router.post("/change-password")
def change_password():
    return auth_service.change_password()

@router.post("/forgot-password")
def forgot_password():
    return auth_service.forgot_password()