from .views import UserProfileAdmin, CityAdmin, ServiceAdmin, HotelAdmin, HotelImageAdmin, RoomAdmin, RoomImageAdmin, BookingAdmin, ReviewAdmin
from fastapi import FastAPI
from sqladmin import Admin
from booking_app.database.db import engine


def setup_admin(booking_app: FastAPI):
    admin = Admin(booking_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(ServiceAdmin)
    admin.add_view(HotelAdmin)
    admin.add_view(HotelImageAdmin)
    admin.add_view(RoomAdmin)
    admin.add_view(RoomImageAdmin)
    admin.add_view(BookingAdmin)
    admin.add_view(ReviewAdmin)