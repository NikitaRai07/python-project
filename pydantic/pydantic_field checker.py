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
from pydantic import BaseModel, EmailStr, Field

class teacher(BaseModel):
    name: str = Field(min_length=3 , max_length=50)
    salary: float = Field(gt=0,lt=90000, description="Must be greater than zero")
    contact_email: EmailStr

item = teacher(
    name= "Sonal",
    salary= "12345",
    contact_email = "abc@gamail.com"
)

print(item)
print(item.model_dump())