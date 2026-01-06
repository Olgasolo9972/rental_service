from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Listing(models.Model):
    HOUSING_TYPE_CHOICES = [
        ('apartment', 'Квартира'),
        ('house', 'Дом'),
        ('room', 'Комната'),
    ]

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='listings'
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    address = models.CharField(max_length=255, default='Unknown address')  # новое обязательное поле
    housing_type = models.CharField(
        max_length=20,
        choices=HOUSING_TYPE_CHOICES
    )
    rooms = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ListingView(models.Model):
    """
    Хранит факт просмотра объявления пользователем
    """
    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name='listing_views'  # <- изменили на уникальное имя
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='listing_views_user'
    )
    viewed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-viewed_at']

    def __str__(self):
        return f'{self.user} → {self.listing}'
