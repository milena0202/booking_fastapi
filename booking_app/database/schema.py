from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime
from booking_app.database.models import RoomTypeChoice, RoomStatusChoices, RoleChoices



class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    age: Optional[int]
    user_image: str
    country: str
    role: RoleChoices
    email: EmailStr
    phone_number: Optional[str]
    hash_password: str


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str

    class Config:
        from_attributes = True


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    age: Optional[int]
    user_image: str
    country: str
    role: str
    email: EmailStr
    phone_number: Optional[str]
    hash_password: str


class CityInputSchema(BaseModel):
    country: str
    city_name: str
    city_image: str


class CityOutSchema(BaseModel):
    id: int
    country: str
    city_name: str
    city_image: str


class ServiceInputSchema(BaseModel):
    service_image: str
    service_name: str


class ServiceOutSchema(BaseModel):
    id: int
    service_image: str
    service_name: str


class HotelInputSchema(BaseModel):
    hotel_name: str
    city_id: int
    hotel_star: int
    street: str
    postal_code: int
    description: str
    service: str
    owner_id: int


class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    city_id: int
    hotel_star: int
    street: str
    postal_code: int
    description: str
    service: str
    owner_id: int


class HotelImageInputSchema(BaseModel):
    hotel_image: str
    hotel_id: int


class HotelImageOutSchema(BaseModel):
    id: int
    hotel_image: str
    hotel_id: int


class RoomInputSchema(BaseModel):
    hotel_id: int
    room_number: int
    price: int
    room_type: RoomTypeChoice
    room_status: RoomStatusChoices
    description: str


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    price: int
    room_type: RoomTypeChoice
    room_status: RoomStatusChoices
    description: str

    class Config:
        orm_mode = True



class RoomImageInputSchema(BaseModel):
    room_id: int
    room_image: str


class RoomImageOutSchema(BaseModel):
    id: int
    room_id: int
    room_image: str

    class Config:
        from_attributes = True


class BookingInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date


class BookingOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date
    created_date: datetime

    class Config:
        from_attributes = True

class ReviewInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    rating: int
    comment: str
    created_date: datetime


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    rating: int
    comment: str
    created_date: datetime

















