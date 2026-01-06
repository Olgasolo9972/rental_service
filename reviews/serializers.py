from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    listing = serializers.IntegerField(
        source='booking.listing.id',
        read_only=True
    )

    class Meta:
        model = Review
        fields = [
            'id',
            'booking',
            'listing',
            'rating',
            'comment',
            'created_at'
        ]
        read_only_fields = ['created_at']
