# it will show error if int value it put in the print statement
'''
from typeguard import typechecked

@typechecked
def greet(user: str) -> str:
    return user

print("users name =", greet(12))  


# Email verification
from pydantic import BaseModel ,EmailStr
# EmailStr
from typing import Optional

class User(BaseModel):
    age :int 
    email :EmailStr
    is_active:bool = True
    nickname : Optional[str] = None

# pydantic automatically validates and converts data
user_data =  {
    "age":"25", # string get converted to int
     "email":"john@example.com",
    "is_active" : "true" # string get converted  to boolean
}

user = User(** user_data) 
print(user_data) # 25(as integer)
print (user.model_dump())# clean dictionary output

'''
# va;idation error
from pydantic import BaseModel ,ValidationError

class User(BaseModel):
    id :int
    name :str
    is_active: bool = True

try:
    User (id = "abc",name="nikita")
except ValidationError as e :
    print(e)