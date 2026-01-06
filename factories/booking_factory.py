import factory
from bookings.models import Booking
from listings.models import Listing
from users.models import User
from faker import Faker
import random
from datetime import timedelta

fake = Faker()

class BookingFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Booking

    listing = factory.LazyFunction(lambda: random.choice(Listing.objects.all()))
    user = factory.LazyFunction(lambda: random.choice(User.objects.filter(role='tenant')))

    # Генерируем start_date случайно в пределах этого года
    start_date = factory.LazyFunction(lambda: fake.date_between(start_date='-30d', end_date='+60d'))

    # Генерируем end_date = start_date + 1-14 дней
    end_date = factory.LazyAttribute(lambda obj: obj.start_date + timedelta(days=random.randint(1, 14)))

    status = 'pending'  # все бронирования изначально pending
