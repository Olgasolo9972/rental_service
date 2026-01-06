import factory
from faker import Faker
from listings.models import Listing
from .user_factory import UserFactory

fake = Faker()

class ListingFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Listing

    title = factory.LazyAttribute(lambda _: fake.sentence(nb_words=4))
    description = factory.LazyAttribute(lambda _: fake.text())
    price = factory.LazyAttribute(lambda _: fake.random_int(min=1000, max=10000))
    city = factory.LazyAttribute(lambda _: fake.city())
    district = factory.LazyAttribute(lambda _: fake.street_name())
    address = factory.LazyAttribute(lambda _: fake.address())
    rooms = factory.LazyAttribute(lambda _: fake.random_int(min=1, max=5))
    housing_type = factory.Iterator(['apartment', 'house', 'room'])
    is_active = True

    owner = factory.SubFactory(UserFactory, role='landlord')
