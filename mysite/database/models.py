from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Date, DateTime, Enum, ForeignKey, Text, Boolean
from enum import Enum as PyEnum
from typing import List, Optional
from datetime import date, datetime

class Status_Choices(str, PyEnum):
    gold = 'gold',
    silver = 'silver',
    bronze = 'bronze',
    simple = 'simple',

class UserProfile(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[str] = mapped_column(String)
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    status: Mapped[Optional[Status_Choices]] = mapped_column(Enum(Status_Choices), default=Status_Choices.simple, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    review_user: Mapped[List['Review']] = relationship(back_populates='user_review',
                                                       cascade='all, delete-orphan')
    token_user: Mapped[List['RefreshToken']] = relationship(back_populates='user_token',
                                                            cascade='all, delete-orphan')

    def __repr__(self) -> str:
        return f"<UserProfile id={self.id} first_name={self.first_name} last_name={self.last_name}>"


class RefreshToken(Base):
    __tablename__ = 'refresh_token'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))

    user_token: Mapped[UserProfile] = relationship(back_populates='token_user')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_name: Mapped[str] = mapped_column(String(32), unique=True)
    category_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    categories: Mapped[List['SubCategory']] = relationship(back_populates='category',
                                                           cascade='all, delete-orphan')


    def __repr__(self) -> str:
         return f"<Category id={self.id} category_name={self.category_name}>"


class SubCategory(Base):
    __tablename__ = 'subcategory'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))
    subcategory_name: Mapped[str] = mapped_column(String(54))
    subcategory_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    category: Mapped[Category] = relationship(Category, back_populates='categories')


    def __repr__(self) -> str:
     return f"<SubCategory id={self.id} subcategory_name={self.subcategory_name}>"


class Product(Base):
    __tablename__ = 'product'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subcategory_id: Mapped[int] = mapped_column(ForeignKey('subcategory.id'))
    product_name: Mapped[str] = mapped_column(String)
    product_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    product_price: Mapped[int] = mapped_column(Integer)
    article_number: Mapped[int] = mapped_column(Integer)
    video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    description: Mapped[str] = mapped_column(Text)
    product_type: Mapped[bool] = mapped_column(Boolean)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    products: Mapped[List['ProductImage']] = relationship(back_populates='product',
                                                          cascade='all, delete-orphan')
    review_product: Mapped[List['Review']] = relationship(back_populates='product_review',
                                                          cascade='all, delete-orphan')

    def __repr__(self) -> str:
     return f"<Product id={self.id} product_name={self.product_name}>"

class ProductImage(Base):
    __tablename__ = 'productImage'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    product: Mapped[Product] = relationship(Product, back_populates='products' )

    def __repr__(self) -> str:
        return f"<Product id={self.id}>"

class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    rating: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    user_review: Mapped[UserProfile] = relationship(UserProfile, back_populates='review_user')
    product_review: Mapped[Product] = relationship(Product, back_populates='review_product')

    def __repr__(self) -> str:
        return f"<Review id={self.id}>"
