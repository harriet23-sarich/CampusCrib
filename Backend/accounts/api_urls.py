
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from . import api_views


urlpatterns = [
    # Student registration
    path(
        'register/',
        api_views.StudentRegistrationAPIView.as_view(),
        name='api_register'
    ),

    # User login
    path(
        'login/',
        TokenObtainPairView.as_view(),
        name='api_login'
    ),

    # Refresh access token
    path(
        'token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    # Get logged-in user details
    path(
        'me/',
        api_views.CurrentUserAPIView.as_view(),
        name='current_user'
    ),
]
