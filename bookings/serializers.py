from rest_framework import serializers
from .models import Booking

class BookingSerializer(serializers.ModelSerializer):
    user_username = serializers.ReadOnlyField(source='user.username')
    listing_title = serializers.ReadOnlyField(source='listing.title')

    class Meta:
        model = Booking
        fields = [
            'id', 'user', 'user_username', 'listing', 'listing_title',
            'start_date', 'end_date', 'status', 'created_at'
        ]
        read_only_fields = ['user', 'status', 'created_at']
