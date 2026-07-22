from sqlalchemy import Column, Integer, String, DateTime, func
from ..database.base import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(150), nullable=False)
    college_id = Column(String(30), unique=True, index=True, nullable=False)
    phone_number = Column(String(15))
    email = Column(String(150))
    branch = Column(String(50))
    year = Column(Integer)
    section = Column(String(20))
    created_at = Column(DateTime, server_default=func.now())
