from fastapi import APIRouter
from typing import List
from app.schemas.monitoring import (
    StatusResponse, 
    CurrentStudentResponse, 
    RecentStudentResponse, 
    CameraActionResponse
)
from app.services import monitoring_service

router = APIRouter()

@router.get("/status", response_model=StatusResponse)
def get_status():
    return monitoring_service.get_system_status()

@router.get("/current", response_model=CurrentStudentResponse)
def get_current():
    return monitoring_service.get_current_student()

@router.get("/recent", response_model=List[RecentStudentResponse])
def get_recent():
    return monitoring_service.get_recent_students()

@router.post("/start-camera", response_model=CameraActionResponse)
def start_camera():
    return monitoring_service.start_camera()

@router.post("/stop-camera", response_model=CameraActionResponse)
def stop_camera():
    return monitoring_service.stop_camera()