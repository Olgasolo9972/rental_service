from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Booking

@receiver(post_save, sender=Booking)
def update_listing_status(sender, instance, **kwargs):
    """
    Управление доступностью объявления в зависимости от статуса бронирования
    """

    listing = instance.listing

    if instance.status == 'confirmed':
        # После подтверждения бронирования объявление недоступно
        listing.is_active = False

    elif instance.status in ['cancelled', 'completed', 'rejected']:
        # После отмены / завершения / отклонения снова доступно
        listing.is_active = True

    listing.save()
