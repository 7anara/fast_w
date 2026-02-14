from typing import List
from mysite.database.models import SubCategory
from mysite.database.schema import SubCategoryOutSchema, SubCategoryInputSchema
from mysite    .database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends

subcategory_router = APIRouter(prefix='/subcategory', tags=['SubCategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@subcategory_router.post('/', response_model=SubCategoryOutSchema)
async def create_subcategory(subcategory: SubCategoryInputSchema,
                             db: Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())

    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)

    return subcategory_db


@subcategory_router.get('/', response_model=List[SubCategoryOutSchema])
async def list_subcategory(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()


@subcategory_router.get('/{subcategory_id}/', response_model=SubCategoryOutSchema)
async def detail_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()

    if not subcategory:
        raise HTTPException(detail='no such subcategory', status_code=400)

    return subcategory


@subcategory_router.put('/{subcategory_id}/', response_model=dict)
async def update_subcategory(subcategory_id: int, subcategory: SubCategoryInputSchema,
                             db: Session = Depends(get_db)):
    subcategory_id = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()

    if not subcategory_id:
        raise HTTPException(detail='no such subcategory', status_code=400)

    for subcategory_key, subcategory_value in subcategory.dict().items():
        setattr(subcategory_id, subcategory_key, subcategory_value)

    db.commit()
    db.refresh(subcategory_id)

    return {'message': 'changed subcategory'}


@subcategory_router.delete('/{subcategory_id}', response_model=dict)
async def delete_subcategory(subcategory_id:int, db: Session = Depends(get_db)):
    subcategory_id = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()

    if not subcategory_id:
        raise HTTPException(detail='no such subcategory', status_code=400)

    db.delete(subcategory_id)
    db.commit()

    return {'message': 'deleted subcategory'}