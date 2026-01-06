from rest_framework.permissions import BasePermission

class IsBookingOwnerOrLandlord(BasePermission):
    def has_object_permission(self, request, view, obj):
        return (
            obj.user == request.user or
            obj.listing.owner == request.user
        )
