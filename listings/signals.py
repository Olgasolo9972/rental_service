from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import ListingView

@receiver(post_save, sender=ListingView)
def increment_listing_views(sender, instance, created, **kwargs):
    """
    При каждом новом просмотре увеличиваем счётчик просмотров
    """
    if created:
        listing = instance.listing
        listing.views_count = listing.views.count()
        listing.save()
