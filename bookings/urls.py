from django.urls import path
from .views import BookingListCreateView, BookingRetrieveUpdateView

urlpatterns = [
    path('', BookingListCreateView.as_view(), name='booking_list_create'),
    path('<int:pk>/', BookingRetrieveUpdateView.as_view(), name='booking_detail'),
]
