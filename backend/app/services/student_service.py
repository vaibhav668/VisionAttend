from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from ..models.student import Student
from ..schemas.student import StudentCreate, StudentUpdate

class StudentService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_students(self, skip: int = 0, limit: int = 100):
        return self.db.query(Student).offset(skip).limit(limit).all()

    def get_student_by_id(self, student_id: int):
        student = self.db.query(Student).filter(Student.id == student_id).first()
        if not student:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
        return student

    def get_student_by_college_id(self, college_id: str):
        return self.db.query(Student).filter(Student.college_id == college_id).first()

    def create_student(self, student_data: StudentCreate):
        if self.get_student_by_college_id(student_data.college_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Student with this college ID already exists"
            )
        
        db_student = Student(**student_data.model_dump())
        self.db.add(db_student)
        self.db.commit()
        self.db.refresh(db_student)
        return db_student

    def update_student(self, student_id: int, student_data: StudentUpdate):
        db_student = self.get_student_by_id(student_id)
        
        update_data = student_data.model_dump(exclude_unset=True)
        
        # Check if college_id is being updated and if it's unique
        if "college_id" in update_data and update_data["college_id"] != db_student.college_id:
            if self.get_student_by_college_id(update_data["college_id"]):
                 raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST, 
                    detail="Student with this college ID already exists"
                )

        for key, value in update_data.items():
            setattr(db_student, key, value)
            
        self.db.commit()
        self.db.refresh(db_student)
        return db_student

    def delete_student(self, student_id: int):
        db_student = self.get_student_by_id(student_id)
        self.db.delete(db_student)
        self.db.commit()
        return True
