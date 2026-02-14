from fastapi import FastAPI
from mysite.api import user, category, subcategory, product, product_image, review, auth
import uvicorn
from mysite.admin.setup import setup_admin
store = FastAPI()
store.include_router(user.user_router)
store.include_router(category.category_router)
store.include_router(subcategory.subcategory_router)
store.include_router(product.product_router)
store.include_router(product_image.product_image_router)
store.include_router(review.review_router)
store.include_router(auth.auth_router)
setup_admin(store)


if __name__ == '__main__':
    uvicorn.run(store, host='127.0.0.1', port=8001)
