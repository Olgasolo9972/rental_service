# bookings/views.py
from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from datetime import timedelta, date

from .models import Booking
from .serializers import BookingSerializer
from .permissions import IsBookingOwnerOrLandlord


class BookingListCreateView(generics.ListCreateAPIView):
    """
    Арендатор:
    - GET → видит только свои бронирования
    - POST → создаёт новое бронирование (status=pending)
    """
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user,
            status='pending'
        )


class BookingRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    """
    Детали бронирования + изменение статуса
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated, IsBookingOwnerOrLandlord]

    def perform_update(self, serializer):
        booking = serializer.instance
        user = self.request.user
        new_status = serializer.validated_data.get('status')

        # АРЕНДОДАТЕЛЬ
        if booking.listing.owner == user:
            if new_status not in ['confirmed', 'rejected']:
                raise PermissionDenied(
                    "Landlord can only confirm or reject booking."
                )
            serializer.save()
            return

        # АРЕНДАТОР
        if booking.user == user:
            if new_status != 'cancelled':
                raise PermissionDenied(
                    "Tenant can only cancel booking."
                )

            limit_date = booking.start_date - timedelta(days=3)
            if date.today() > limit_date:
                raise PermissionDenied(
                    "Cancellation is allowed no later than 3 days before check-in."
                )

            serializer.save()
            return

        # Если пользователь не владелец и не арендатор
        raise PermissionDenied("You do not have permission to perform this action.")
