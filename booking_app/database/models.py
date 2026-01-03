from booking_app.database.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Text, ForeignKey, Date, DateTime
from enum import Enum as PyEnum
from typing import Optional, List
from datetime import date, datetime



class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'


class RoomTypeChoice(str, PyEnum):
    lux = 'lux'
    family = 'family'
    standard = 'standard'
    double = 'double'


class RoomStatusChoices(str, PyEnum):
    occupied = 'occupied'
    booked = 'booked'
    available = 'available'



class UserProfile(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String(30))
    age: Mapped[Optional[int]] = mapped_column(Integer)
    user_image: Mapped[str] = mapped_column(String)
    country: Mapped[str] = mapped_column(String(100))
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    email: Mapped[str] = mapped_column(String, unique=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String)
    hash_password: Mapped[str] = mapped_column(String, nullable=False)

    hotels: Mapped[List["Hotel"]] = relationship(
        "Hotel", back_populates="owner"
    )
    bookings: Mapped[List["Booking"]] = relationship(
        "Booking", back_populates="user"
    )
    reviews: Mapped[List["Review"]] = relationship(
        "Review", back_populates="user"
    )
    user_token: Mapped[List["RefreshToken"]] = relationship(
        "RefreshToken", back_populates="user")


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='user_token')
    token: Mapped[str] = mapped_column(String, nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country: Mapped[str] = mapped_column(String(100))
    city_name: Mapped[str] = mapped_column(String(100), unique=True)
    city_image: Mapped[str] = mapped_column(String)

    hotels: Mapped[List["Hotel"]] = relationship(
        "Hotel", back_populates="city"
    )



class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_image: Mapped[str] = mapped_column(String)
    service_name: Mapped[str] = mapped_column(String(100), unique=True)



class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(100), unique=True)

    city_id: Mapped[int] = mapped_column(ForeignKey("city.id"))
    city: Mapped["City"] = relationship(
        "City", back_populates="hotels"
    )

    owner_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    owner: Mapped["UserProfile"] = relationship(
        "UserProfile", back_populates="hotels"
    )

    hotel_star: Mapped[Optional[int]] = mapped_column(Integer)
    street: Mapped[str] = mapped_column(String(100))
    postal_code: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text)
    service: Mapped[str] = mapped_column(String(100))

    hotel_images: Mapped[List["HotelImage"]] = relationship(
        "HotelImage", back_populates="hotel"
    )
    rooms: Mapped[List["Room"]] = relationship(
        "Room", back_populates="hotel"
    )
    bookings: Mapped[List["Booking"]] = relationship(
        "Booking", back_populates="hotel"
    )
    reviews: Mapped[List["Review"]] = relationship(
        "Review", back_populates="hotel"
    )



class HotelImage(Base):
    __tablename__ = 'hotel_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_image: Mapped[str] = mapped_column(String)

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel: Mapped["Hotel"] = relationship(
        "Hotel", back_populates="hotel_images"
    )



class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel: Mapped["Hotel"] = relationship(
        "Hotel", back_populates="rooms"
    )

    room_number: Mapped[int] = mapped_column(Integer)
    price: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[RoomTypeChoice] = mapped_column(Enum(RoomTypeChoice))
    room_status: Mapped[RoomStatusChoices] = mapped_column(Enum(RoomStatusChoices))
    description: Mapped[str] = mapped_column(Text)

    bookings: Mapped[List["Booking"]] = relationship(
        "Booking", back_populates="room"
    )



class RoomImage(Base):
    __tablename__ = 'room_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_image: Mapped[str] = mapped_column(String)

    room_id: Mapped[int] = mapped_column(ForeignKey("room.id"))
    room: Mapped["Room"] = relationship("Room")



class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user: Mapped["UserProfile"] = relationship(
        "UserProfile", back_populates="bookings"
    )

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel: Mapped["Hotel"] = relationship(
        "Hotel", back_populates="bookings"
    )

    room_id: Mapped[int] = mapped_column(ForeignKey("room.id"))
    room: Mapped["Room"] = relationship(
        "Room", back_populates="bookings"
    )

    check_in: Mapped[date] = mapped_column(Date, default=date.today)
    check_out: Mapped[date] = mapped_column(Date, default=date.today)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)



class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user: Mapped["UserProfile"] = relationship(
        "UserProfile", back_populates="reviews"
    )

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel: Mapped["Hotel"] = relationship(
        "Hotel", back_populates="reviews"
    )

    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
