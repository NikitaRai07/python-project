# email verification
from pydantic import BaseModel ,EmailStr
# EmailStr
from typing import Optional

class User(BaseModel):
    age :int 
    email :EmailStr
    is_active:bool = True
    nickname : Optional[str] = None