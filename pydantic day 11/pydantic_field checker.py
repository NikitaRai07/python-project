# check if values is less than 100
'''
from pydantic import BaseModel,EmailStr,Field
# install pip install 'pydantic[email]' first

class product(BaseModel):
    title: str = Field(min_length=3,max_length=50)
    price:float= Field(gt=0,lt=100,description="must be greater than zero")
    contact_email:EmailStr

item = product(title="laptop",price=999.56,contact_email="sales@gmail.com")

'''
# teacher example 
'''
from pydantic import BaseModel, EmailStr, Field

class teacher(BaseModel):
    name: str = Field(min_length=3 , max_length=50)
    salary: float = Field(gt=0,lt=90000, description="Must be greater than zero")
    contact_email: EmailStr

item = teacher(
    name= "Swara",
    salary= "12345",
    contact_email = "abc@gamail.com"
)

print(item)
print(item.model_dump())

'''

# create student registration check field of name ,email,age
'''
from pydantic import BaseModel,EmailStr,Field
class student(BaseModel):
    name: str = Field(min_length=3 , max_length=30)
    email: EmailStr
    age:int =Field(gte =18,description="must be greater than 18")# gte=greater than equal to


item = student(
    name= "swara",
    email = "abc@gamail.com",
    age=18
)

print(item)
print(item.model_dump())
'''

# create student registration check field of name ,email,age but take input from user
from pydantic import BaseModel,EmailStr,Field
class student(BaseModel):

    name: str = Field(min_length=3 , max_length=30)
    email: EmailStr
    age:int =Field(ge =18,description="age must be greater than 18")# gte=greater than equal to

ask = {
    "name": input("Enter your name: "),
    "email": input("Enter your email: "),
    "age": input("Enter your age: ")
}

item = student(**ask)
print(item)
print(item.model_dump())