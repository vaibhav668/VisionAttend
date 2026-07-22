from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class StudentBase(BaseModel):
    student_name: str
    college_id: str
    phone_number: Optional[str] = None
    email: Optional[EmailStr] = None
    branch: Optional[str] = None
    year: Optional[int] = None
    section: Optional[str] = None

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    student_name: Optional[str] = None
    college_id: Optional[str] = None
    phone_number: Optional[str] = None
    email: Optional[EmailStr] = None
    branch: Optional[str] = None
    year: Optional[int] = None
    section: Optional[str] = None

class StudentResponse(StudentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
