from pydantic import BaseModel, EmailStr, Field

# class product(BaseModel):
#     title:str = Field(min_length= 3, max_length=50)
#     price:float = Field(gt = 0, description="Must be greater than Zero")
#     contact_email: EmailStr

# item = product(title="laptop", price="90.2", contact_email="maib@naod.com")

# print(item)


# class teacher(BaseModel):
#     name: str = Field(min_length=2, max_length=50)
#     salary: float = Field(gt=0, lt=90000)
#     email: EmailStr

# t1 = teacher(name="aohak", salary=6843.63, email="eaif@bua.com")

# print(t1)

class Student_Registration(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    email:EmailStr
    age: int = Field(gt=18)

name = input("Enter your Name: ")
Email = input("Enter your Email: ")
age = input("Enter your Age: ")
data = Student_Registration(name= name, email=Email, age=age)
print(data)