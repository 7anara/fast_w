from pydantic import BaseModel, EmailStr
from .models import Status_Choices
from typing import Optional
from datetime import date


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]

class UserLoginSchema(BaseModel):
    username: str
    password: str

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    status: Status_Choices
    phone_number: Optional[str]
    date_register: date

class CategoryInputSchema(BaseModel):
    category_name: str
    category_image: Optional[str]

class CategoryOutSchema(BaseModel):
    id: int
    category_name: str
    category_image: Optional[str]


class SubCategoryInputSchema(BaseModel):
    category_id: int
    subcategory_name: str
    subcategory_image: str

class SubCategoryOutSchema(BaseModel):
    id: int
    category_id: int
    subcategory_name: str
    subcategory_image: str

class ProductInputSchema(BaseModel):
    subcategory_id: int
    product_name: str
    product_image: str
    product_price: int
    product_type: bool
    video: str
    description: str

class ProductOutSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    product_image: str
    product_price: int
    product_type: bool
    video: str
    description: str
    created_date: date


class ProductImageInputSchema(BaseModel):
    product_image: str

class ProductImageOutSchema(BaseModel):
    id: int
    product_image: str


class ReviewInputSchema(BaseModel):
    user_id: int
    product_id: int
    comment: str
    rating: int

class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    comment: str
    rating: int
