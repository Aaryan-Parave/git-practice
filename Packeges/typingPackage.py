from pydantic import BaseModel, EmailStr, ValidationError
from typing import Optional

class User(BaseModel):
    age: int
    name: str
    email: EmailStr #
    is_active: bool = True
    # nickname: Optional[str] = None


try:
    user = User(age = "10", name = "Ajke", email = "EHi@mai.com")
    print(user)

    print(user.age)
    print(user.is_active)
except ValidationError as e:
    print(e)


# user_data = {
#     "age": "25", 
#     "email": "john@example.com", #
#     "is_active": "true" 
# }

# user = User(**user_data)

# print(user.age) 
# print(user.model_dump()) 


# def greet(User):
#     return User

# print("Hello There ", greet(156335))