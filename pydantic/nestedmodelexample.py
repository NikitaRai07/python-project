# nested example
from pydantic import BaseModel

class Address (BaseModel):
    city :str
    zip_code : str

class Customer(BaseModel):
    name: str
    address: Address

data = {
    "name": "divya",
    "address":{"city":"mumbai","zip_code":"400001"}
}

customer = Customer(**data)
print (customer.address.city)
# print mumbai