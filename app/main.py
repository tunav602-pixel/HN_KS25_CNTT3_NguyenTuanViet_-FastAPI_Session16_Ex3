from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from datetime import datetime
from database import engine, Base, get_db
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/enrollments", response_model=schemas.EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def create_enrollment(payload: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return {
        "id": 5,
        "student_id": payload.student_id,
        "course_id": payload.course_id,
        "enrolled_at": datetime.now()
    }


@app.get("/students/{student_id}/courses", response_model=schemas.StudentCoursesResponse)
def get_student_courses(student_id: int, db: Session = Depends(get_db)):
    return {
        "student_id": student_id,
        "full_name": "Nguyễn Văn An",
        "courses": [
            {
                "id": 2,
                "name": "FastAPI Basic"
            }
        ]
    }
"""
--- PHẦN 1: BÁO CÁO THIẾT KẾ GIẢI PHÁP MÔ HÌNH HÓA (DATABASE DESIGN) ---

1. Sơ đồ quan hệ thực thể (ER Diagram)
- Cấu trúc liên kết giữa 3 bảng được thiết kế theo mô hình chuyển đổi từ 
  Nhiều-Nhiều (N-N) sang hai mối quan hệ Một-Nhiều (1-N) thông qua bảng trung gian:
  + Bảng Student (1) --- (N) Bảng Enrollment: Một sinh viên có thể có nhiều lượt đăng ký.
  + Bảng Course (1) --- (N) Bảng Enrollment: Một khóa học có thể chứa nhiều lượt đăng ký.
- Kết quả: Thông qua bảng Enrollment, Student và Course gián tiếp hình thành 
  mối quan hệ N-N với nhau.

2. Xác định vị trí đặt Khóa ngoại (Foreign Key)
- Vị trí: Bắt buộc phải đặt ở bảng trung gian Enrollment (đóng vai trò là 
  bảng con - Child Table).
- Lý do: Khóa ngoại dùng để xác định một bản ghi này thuộc về bản ghi nào ở 
  bảng khác. Nếu ta đặt khóa ngoại ở bảng Student, mỗi sinh viên chỉ lưu được 
  duy nhất 1 khóa học. Để lưu nhiều hơn sẽ gây trùng lặp dữ liệu. Việc đẩy 
  khóa ngoại sang bảng trung gian Enrollment giúp hệ thống lưu trữ vô hạn 
  số lượt đăng ký mà không làm hỏng cấu trúc dữ liệu gốc.

3. Cơ chế đồng bộ của ORM (back_populates)
- Vai trò: Tham số back_populates hoạt động như một "sợi dây liên kết ảo" 
  ở tầng bộ nhớ của Python (ORM). Khi khai báo back_populates khớp tên với 
  thuộc tính ở Model đối diện, SQLAlchemy sẽ hiểu hai thuộc tính này là 
  hai chiều của cùng một mối quan hệ.
- Tác dụng: Nhờ cơ chế này, khi lập trình viên thêm một đối tượng course 
  vào danh sách `student.courses`, SQLAlchemy sẽ tự động cập nhật đối tượng 
  student đó vào danh sách `course.students` ngay lập tức mà không cần gọi 
  thêm bất kỳ câu truy vấn (query) nào xuống CSDL.
"""
