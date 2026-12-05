from pydantic import BaseModel

class Address(BaseModel):
    city: str
    zip_code: str

class Customer(BaseModel):
    name: str
    address: Address

data = {
    "name": "jhado",
    "address": {"city": "Mumbai", "zip_code": "5vyt5416"}
}

customer = Customer(**data)
print(customer.address.city)
print(customer)