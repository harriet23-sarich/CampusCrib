
from django.urls import path

from .api_views import (
    PropertyRequestListCreateAPIView,
    PropertyRequestManageAPIView,
)


urlpatterns = [

    # List property requests and create new requests
    path(
        '',
        PropertyRequestListCreateAPIView.as_view(),
        name='api_property_requests'
    ),

    # Accept, reject or cancel a request
    path(
        '<int:pk>/manage/',
        PropertyRequestManageAPIView.as_view(),
        name='api_manage_property_request'
    ),

]
