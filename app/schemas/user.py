from pydantic import BaseModel, EmailStr
from typing import Optional

class UserSignupSchema(BaseModel):
    name: Optional[str] = None
    email: EmailStr
    password: str 
    profile: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

