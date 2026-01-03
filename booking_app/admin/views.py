from booking_app.database.models import UserProfile, City, Service, Hotel, HotelImage, Room, RoomImage, Booking, Review
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class CityAdmin(ModelView, model=City):
    column_list = [City.id, City.city_name]


class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.id, Service.service_name]


class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.id, Hotel.hotel_name]


class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.id]


class RoomAdmin(ModelView, model=Room):
    column_list = [Room.id, Room.room_type]


class RoomImageAdmin(ModelView, model=RoomImage):
    column_list = [RoomImage.id]


class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.id]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id]


