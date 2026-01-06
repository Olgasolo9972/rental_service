from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Users
    path('api/users/', include('users.urls')),

    # Listings
    path('api/listings/', include('listings.urls')),  # <-- исправлено

    # Bookings
    path('api/bookings/', include('bookings.urls')),

    # Reviews
    path('api/reviews/', include('reviews.urls')),

    # JWT аутентификация (дополнительно, если нужно прям на корне)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
