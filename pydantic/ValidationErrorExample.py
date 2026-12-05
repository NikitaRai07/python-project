from pydantic import BaseModel ,ValidationError

class User(BaseModel):
    id :int
    name :str
    is_active: bool = True # even its in string pydantic converts into true

user=User(id="101",name="aryan")
print(user.id)
print(user.is_active)
'''
try:
    User (id = "101",name="nikita")# id is in the str it get converted into bool
except ValidationError as e :
    print(e)
    '''