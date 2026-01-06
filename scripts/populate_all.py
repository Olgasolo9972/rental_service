import os
import django
import random
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rental_service.settings')
django.setup()

from users.models import User
from listings.models import Listing
from bookings.models import Booking
from reviews.models import Review

from factories.user_factory import UserFactory
from factories.listing_factory import ListingFactory
from factories.booking_factory import BookingFactory
from factories.review_factory import ReviewFactory

# Создаем пользователей
print("Creating users...")
for _ in range(5):
    UserFactory(role='tenant')
for _ in range(3):
    UserFactory(role='landlord')

print("Users created:", User.objects.count())

# Создаем объявления
print("Creating listings...")
for _ in range(10):
    ListingFactory()

print("Listings created:", Listing.objects.count())

# Создаем бронирования
print("Creating bookings...")
confirmed_bookings = []

listings = list(Listing.objects.all())
tenants = list(User.objects.filter(role='tenant'))

for _ in range(10):
    listing = random.choice(listings)
    tenant = random.choice(tenants)

    start_date = date.today() + timedelta(days=random.randint(1, 30))
    end_date = start_date + timedelta(days=random.randint(2, 7))

    booking = Booking.objects.create(
        listing=listing,
        user=tenant,
        start_date=start_date,
        end_date=end_date,
        status='confirmed'  # сразу подтверждаем для тестов
    )
    confirmed_bookings.append(booking)

print("Bookings created:", Booking.objects.count())

# Создаем отзывы
print("Creating reviews...")
for booking in confirmed_bookings:
    ReviewFactory(booking=booking)

print("Reviews created:", Review.objects.count())

print("All done!")
