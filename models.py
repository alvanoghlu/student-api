
from typing import Annotated

from pydantic import BaseModel, Field, ValidationError


class GradeIn(BaseModel):
    subject: str
    value: int = Field(ge=0, le=100)


class StudentIn(BaseModel):
    name: str = Field(min_length=2)
    grades: list[GradeIn]


if __name__ == "__main__":
    test_cases = [
        {
            "name": "Ali",
            "grades": [
                {"subject": "Python", "value": 85},
                {"subject": "SQL", "value": 90}
            ]
        },
        {
            "name": "A",
            "grades": [{"subject": "Python", "value": 85}]
        },
        {
            "name": "Ali",
            "grades": [{"subject": "Python", "value": "x"}]
        },
        {
            "name": "Ali",
            "grades": [{"subject": "Python", "value": 150}]
        },
        {
            "name": "Ali",
            "grades": "70"
        },
        {
            "grades": [{"subject": "Python", "value": 85}]
        },
        {
            "name": "Ali",
            "grades": [
                {"subject": "Python", "value": "70"},
                {"subject": "SQL", "value": "85"}
            ]
        }
    ]

    for data in test_cases:
        try:
            student = StudentIn(**data)
            print("Valid:", student.model_dump())

        except ValidationError as e:
            print("Invalid:", e.errors())

        print("-" * 50)
