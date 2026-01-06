# factories/review_factory.py
import factory
import random
from faker import Faker
from reviews.models import Review
from bookings.models import Booking

fake = Faker()


class ReviewFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Review

    # выбираем случайное бронирование со статусом 'confirmed'
    booking = factory.LazyFunction(
        lambda: random.choice(
            list(Booking.objects.filter(status='confirmed'))
        )
    )

    rating = factory.LazyAttribute(lambda _: random.randint(1, 5))
    comment = factory.LazyAttribute(lambda _: fake.text())
