from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CourseSchema(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)

class StudentCoursesResponse(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseSchema]

    model_config = ConfigDict(from_attributes=True)