# reviews/models.py
from django.db import models
from django.conf import settings
from bookings.models import Booking


class Review(models.Model):
    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='reviews',
        null=True,  # позволяет оставлять пустым для старых записей
        blank=True
    )
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for {self.booking}"
