from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from .models import Review
from .serializers import ReviewSerializer
from bookings.models import Booking


class ReviewListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/reviews/listing/<listing_id>/ → список отзывов по конкретному объявлению
    POST /api/reviews/listing/<listing_id>/ → создать отзыв по бронированию
    """
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        listing_id = self.kwargs.get('listing_id')
        return Review.objects.filter(booking__listing_id=listing_id)

    def perform_create(self, serializer):
        listing_id = self.kwargs.get('listing_id')
        booking_id = self.request.data.get('booking')

        # Проверяем, что указанное бронирование существует, завершено и принадлежит текущему пользователю
        try:
            booking = Booking.objects.get(
                id=booking_id,
                user=self.request.user,
                status='completed',
                listing_id=listing_id
            )
        except Booking.DoesNotExist:
            raise PermissionDenied(
                "You can leave a review only for completed bookings of this listing."
            )

        serializer.save(booking=booking)


class ReviewRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET / PUT / PATCH / DELETE → отдельный отзыв
    """
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]
