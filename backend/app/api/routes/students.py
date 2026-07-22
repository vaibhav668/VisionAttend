from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from ...database.session import get_db_session
from ...schemas.student import StudentCreate, StudentUpdate, StudentResponse
from ...services.student_service import StudentService

router = APIRouter()

def get_student_service(db: Session = Depends(get_db_session)) -> StudentService:
    return StudentService(db)

@router.get("/", response_model=List[StudentResponse])
def get_students(skip: int = 0, limit: int = 100, service: StudentService = Depends(get_student_service)):
    return service.get_all_students(skip=skip, limit=limit)

@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, service: StudentService = Depends(get_student_service)):
    return service.get_student_by_id(student_id)

@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, service: StudentService = Depends(get_student_service)):
    return service.create_student(student)

@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student: StudentUpdate, service: StudentService = Depends(get_student_service)):
    return service.update_student(student_id, student)

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, service: StudentService = Depends(get_student_service)):
    service.delete_student(student_id)
