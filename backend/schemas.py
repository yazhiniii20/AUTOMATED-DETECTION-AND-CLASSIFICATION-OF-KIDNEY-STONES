from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    email: str
    password: str
    full_name: str
    age: Optional[int] = None
    gender: Optional[str] = None

class UserLogin(BaseModel):
    username: str
    password: str
