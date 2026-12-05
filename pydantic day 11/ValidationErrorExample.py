# validation error
from pydantic import BaseModel ,ValidationError
'''
class User(BaseModel):
    id :int
    name :str
    is_active: bool = True # even its in string pydantic converts into true

user=User(id="101",name="aryan")
print(user.id)
print(user.is_active)


# try:
    User (id = "101",name="nikita")# id is in the str it get converted into bool
except ValidationError as e :
    print(e)
   
'''
# pydantic automatically validates and converts data

from pydantic import BaseModel, EmailStr

class User(BaseModel):
    age: int
    email: EmailStr
    is_active: bool = True

user_data = {
    "age": "25",                # string gets converted to int
    "email": "john@example.com",
    "is_active": "true"         # string gets converted to boolean
}

user = User(**user_data)
print(user.age)                 # 25 (as integer)
print(user.model_dump())        # {'age': 25, 'email': 'john@example.com', 'is_active': True}
