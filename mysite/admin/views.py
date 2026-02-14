from mysite.database.models import (UserProfile, SubCategory, Product, ProductImage, Review, Category)
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [
        UserProfile.id,
        UserProfile.first_name,
        UserProfile.last_name,
        UserProfile.username,
        UserProfile.email,
        UserProfile.password,
        UserProfile.age,
        UserProfile.phone_number,

    ]
    name = 'user'
    name_plural = 'users'

class CategoryAdmin(ModelView, model=Category):
    column_list = [
        Category.id,
        Category.category_name,
        Category.category_image,

    ]

class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [
        SubCategory.id,
        SubCategory.category_id,
        SubCategory.subcategory_name,
        SubCategory.subcategory_image,
    ]

class ProductAdmin(ModelView, model=Product):
    column_list = [
        Product.id,
        Product.subcategory_id,
        Product.product_name,
        Product.product_image,
        Product.product_price,
        Product.description,
        Product.article_number,
        Product.video,
        Product.product_type,
        Product.created_date,
    ]

class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [
        ProductImage.id,
        ProductImage.product_id,
        ProductImage.product_image,
    ]



class ReviewAdmin(ModelView, model=Review):
    column_list = [
        Review.id,
        Review.comment,
        Review.rating,
        Review.user_id,
        Review.product_id,
    ]

