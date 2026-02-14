from typing import List
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageOutSchema, ProductImageInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends

product_image_router = APIRouter(prefix='/product_image', tags=['Product_image'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_image_router.post('/', response_model=ProductImageOutSchema)
async def create_product_image(product_image: ProductImageInputSchema,
                               db: Session = Depends(get_db)):
    product_image = ProductImage(**product_image.dict())

    db.add(product_image)
    db.commit()
    db.refresh(product_image)

    return product_image


@product_image_router.get('/', response_model=List[ProductImageOutSchema])
async def list_product_image(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/{product_image_id}', response_model=ProductImageOutSchema)
async def detail_product_image(product_image_id: int,
                               db: Session = Depends(get_db)):
    product_image = db.query(ProductImage).filter(ProductImage.id==product_image_id).first()

    if not product_image:
        raise HTTPException(detail='no image this product ', status_code=dict)

    return product_image


@product_image_router.put('/{product-id}', response_model=dict)
async def update_product_image(product_image_id: int,
                               product_image: ProductImageInputSchema,
                               db: Session = Depends(get_db)):
    product_image = db.query(ProductImage).filter(ProductImage.id==product_image_id).first()

    if not product_image:
        raise HTTPException(detail='no image this product', status_code=400)

    db.commit()
    db.refresh(product_image)

    return {'message': 'changed product image'}


@product_image_router.delete('/{product_id}', response_model=dict)
async def delete_product_image(product_image_id: int,
                               db: Session = Depends(get_db)):
    product_image_id = db.query(ProductImage).filter(ProductImage.id==product_image_id).first()

    if not product_image_id:
        raise HTTPException(detail='no image this product')

    db.delete(product_image_id)
    db.commit()

    return {'message': 'deleted product image'}