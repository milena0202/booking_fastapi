from fastapi import APIRouter, Depends, HTTPException
from booking_app.database.models import City
from booking_app.database.schema import CityInputSchema, CityOutSchema
from booking_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

city_router = APIRouter(prefix='/city', tags=['City'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@city_router.post('/', response_model=CityOutSchema)
async def create_city(city: CityInputSchema, db: Session = Depends(get_db)):
    city_db = City(**city.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.get('/', response_model=List[CityOutSchema])
async def list_city(db: Session = Depends(get_db)):
    return db.query(City).all()


@city_router.get('/{user_id}/', response_model=CityOutSchema)
async def detail_city(city_id: int, db: Session = Depends(get_db)):
    city = db.query(City).filter(City.id==city_id).first()
    if not city:
        raise HTTPException(status_code=400, detail='Мындый id адам жок')

    return city


@city_router.put('/{city_id}/', response_model=dict)
async def update_city(city_id: int, city: CityInputSchema,
                          db: Session = Depends(get_db)):
   city_db = db.query(City).filter(City.id==city_id).first()
   if not city_db:
        raise HTTPException(status_code=400, detail='Мындай категори жок')

   for city_key, city_value in city.dict().items():
       setattr(city_db, city_key, city_value)

   db.commit()
   db.refresh(city_db)
   return {'message': 'Категори озгорду'}


@city_router.delete('/{city_id}/', response_model=dict)
async def delete_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(status_code=400, detail='Мындай категори жок')

    db.delete(city_db)
    db.commit()
    return {'massege': 'Категори удален'}