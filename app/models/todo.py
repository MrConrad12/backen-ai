from pydantic import BaseModel

class TodoCreate(BaseModel):
    name: str
    isCompleted: bool

class TodoResponse(TodoCreate):
    id: int
    name: str

