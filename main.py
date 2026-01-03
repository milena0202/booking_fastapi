import uvicorn
from fastapi import FastAPI
from booking_app.api import users, city, service, hotel, hotel_image, room, room_image, booking, review, auth
from booking_app.api.users import users_router
from  booking_app.admin.setup import setup_admin

booking_app = FastAPI(title='Store Project')
booking_app.include_router(users.users_router)
booking_app.include_router(city.city_router)
booking_app.include_router(service.service_router)
booking_app.include_router(hotel.hotel_router)
booking_app.include_router(hotel_image.hotel_image_router)
booking_app.include_router(room.room_router)
booking_app.include_router(room_image.room_image_router)
booking_app.include_router(booking.booking_router)
booking_app.include_router(auth.auth_router)
booking_app.include_router(review.review_router)
setup_admin(booking_app)


if __name__ == '__main__':
    uvicorn.run(booking_app, host='127.0.0.1', port=8001)