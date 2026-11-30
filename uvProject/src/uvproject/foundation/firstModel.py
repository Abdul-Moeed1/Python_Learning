from pydantic import BaseModel , Field , field_validator , model_validator, computed_field , ConfigDict
from typing import List, Dict , Optional 
from datetime import datetime

# class UserType(BaseModel):
#     id: int
#     name :str
#     isActive : bool

# class ProductType(BaseModel):
#     id:int
#     name:str
#     price:float
#     inStock:bool = True

# class CartType(BaseModel):
#     userId: int
#     items : List[str]
#     quantities: Dict[str, int]

# class BlogPost(BaseModel):
#     title: str
#     content: str
#     imageUrl : Optional[str] = None

# inputData = {"id" :4435 , "name" : "Harry" , "isActive" : "True"}

# user = UserType(**inputData)
# print(user)


# class Employee(BaseModel):
#     id:int
#     name: str = Field(... , min_length=4 , max_length=100 , examples=["Harry"]  )
#     department : Optional[str] = "General"
#     salary: float = Field(... , ge=40000)

# empInput = {"id" : 345 , "name" : "Harry" , "department" : "Development", "salary": "50000" , "age":43}

# emp = Employee(**empInput)
# print(emp)


# class UserModel(BaseModel):
#     name : str

#     @field_validator("name")
#     def validateName(cls , val):
#         if len(val) < 5:
#             raise ValueError("Name can not be less then 5 letters")
#         else:
#             return val

        
# inputValue = {"name" : "abc"}

# user = UserModel(**inputValue)
# print(user)


# class signupForm(BaseModel):
#     password : str
#     confirmPassword:  str

#     @model_validator(mode="after")
#     def passwordMatch(self):
#         if self.password != self.confirmPassword : 
#             raise ValueError("Passwords do not match.")
#         else:
#             return self

    
# inputValue = {"password" : "abc" , "confirmPassword" : "abc" }

# user = signupForm(**inputValue)
# print(user)


# class Product(BaseModel):
#     price : int
#     quantity : int

#     @computed_field
#     @property
#     def totalPrice(self) -> int:
#         return self.price * self.quantity

    
# inputValue = {"price" : "23" , "quantity" : "232" }

# user = Product(**inputValue)
# print(user)


# class BookingModel(BaseModel):
#     userId : int
#     roomId: int
#     nights: int = Field(..., ge=1)
#     ratePerNight: float

#     @computed_field
#     @property
#     def totalAmount(self) -> float :
#         return self.nights * self.ratePerNight

# inputValue = {"userId" : "23" ,"roomId" : "23" , "nights" : "1" ,"ratePerNight" : "1500" }

# item = BookingModel(**inputValue)
# print(item)


# class Address(BaseModel):
#     street: str
#     city : str

# class User(BaseModel):
#     name: str
#     address: Address

# address = Address(**{"street" : "Multan Road" , "city" : "Lahore"})
# print(address)

# user = User(name="Harry" , address=address)
# print(user)


# class Comment(BaseModel):
#     content: str
#     replies: Optional[List['Comment']] = None

# Comment.model_rebuild()

# comment =  Comment(content = "Goodbye world" , replies=[Comment(content = "Hello world") , Comment(content = "Software eng is dead")])
# print(comment)



class Address(BaseModel):
    street: str
    city : str

class User(BaseModel):
    name: str
    address: Address
    createdAt: datetime

    model_config = ConfigDict(json_encoders={datetime : lambda v : v.strftime('%d-%m-%Y %H:%M:%S')})



address = Address(**{"street" : "Multan Road" , "city" : "Lahore"})
print(address)

user = User(name="Harry" , address=address , createdAt=datetime(2026 ,11,21 ,5, 3,2 , 3))
print(user)
print("===========================")
print(user.model_dump())
print("===========================")
print(user.model_dump_json())

