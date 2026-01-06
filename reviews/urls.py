from django.urls import path
from .views import ReviewListCreateView, ReviewRetrieveUpdateDestroyView

urlpatterns = [
    # Список и создание отзывов для конкретного объявления
    path('listing/<int:listing_id>/', ReviewListCreateView.as_view(), name='review_list_create'),
    # Просмотр, редактирование и удаление конкретного отзыва
    path('<int:pk>/', ReviewRetrieveUpdateDestroyView.as_view(), name='review_detail'),
]
