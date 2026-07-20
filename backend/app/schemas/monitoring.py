from pydantic import BaseModel
from typing import List

class StatusResponse(BaseModel):
    camera_status: str
    ai_status: str
    database_status: str

class CurrentStudentResponse(BaseModel):
    student_name: str
    college_id: str
    branch: str
    year: int
    entry_time: str
    confidence: str

class RecentStudentResponse(BaseModel):
    student_name: str
    time: str

class CameraActionResponse(BaseModel):
    message: str