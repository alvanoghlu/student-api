from database import SessionLocal
from db_models import Student


with SessionLocal() as db:
    new_student = Student(name="Rashad")

    db.add(new_student)
    db.commit() 

    print("Student added:", new_student.name)