from rest_framework import serializers
from .models import Listing

class ListingSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Listing
        fields = ['id', 'title', 'description', 'city', 'district', 'price', 'rooms',
                  'housing_type', 'is_active', 'created_at', 'owner']
