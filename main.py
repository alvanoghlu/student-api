from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from db_models import Student, User
from models import StudentIn, StudentOut, UserIn, UserOut
from security import hash_password

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/students", response_model=list[StudentOut])
def list_students(db: Session = Depends(get_db)):
    students = db.scalars(select(Student)).all()

    return students


@app.get("/students/{student_id}", response_model=StudentOut)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@app.post("/students", response_model=StudentOut, status_code=201)
def create_student(student: StudentIn, db: Session = Depends(get_db)):
    obj = Student(name=student.name)

    db.add(obj)
    db.commit()
    db.refresh(obj)

    return obj


@app.put("/students/{student_id}", response_model=StudentOut)
def update_student(student_id: int, student: StudentIn, db: Session = Depends(get_db)):
    obj = db.get(Student, student_id)

    if obj is None:
        raise HTTPException(status_code=404, detail="Student not found")

    obj.name = student.name

    db.commit()
    db.refresh(obj)

    return obj


@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    obj = db.get(Student, student_id)

    if obj is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(obj)
    db.commit()


@app.post("/register", response_model=UserOut, status_code=201)
def register_user(user: UserIn, db: Session = Depends(get_db)):
    existing_user = db.scalar(select(User).where(User.email == user.email))

    if existing_user:
        raise HTTPException(status_code=409, detail="Email already registered")

    hashed_password = hash_password(user.password)

    new_user = User(
        email=user.email,
        hashed_password=hashed_password,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
