from pydantic import BaseModel, ConfigDict, Field


class StudentIn(BaseModel):
    name: str = Field(min_length=2)


class StudentOut(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)
