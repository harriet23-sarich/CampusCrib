
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .api_views import (
    PropertyAPIView,
    PropertyImageAPIView,
    PropertyVideoAPIView,
    PropertyRatingAPIView,
)


router = DefaultRouter()

router.register(
    'properties',
    PropertyAPIView,
    basename='api_properties'
)


urlpatterns = [

    # Property listing, creation, editing and deletion
    path('', include(router.urls)),

    # Property photo uploads
    path(
        'properties/<int:property_id>/images/',
        PropertyImageAPIView.as_view(),
        name='api_property_images'
    ),

    # Property video uploads
    path(
        'properties/<int:property_id>/videos/',
        PropertyVideoAPIView.as_view(),
        name='api_property_videos'
    ),

    # Property ratings
    path(
        'properties/<int:property_id>/rate/',
        PropertyRatingAPIView.as_view(),
        name='api_rate_property'
    ),
]

