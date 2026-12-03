
from django.shortcuts import get_object_or_404

from rest_framework import viewsets, generics
from rest_framework.permissions import BasePermission, IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from .models import Property, PropertyImage, PropertyVideo
from .serializers import (
    PropertySerializer,
    PropertyImageSerializer,
    PropertyVideoSerializer,
)


class PropertyPermission(BasePermission):

    def has_permission(self, request, view):

        user = request.user

        if not user.is_authenticated:
            return False

        if user.is_superuser:
            return True

        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return user.role in ['STUDENT', 'LANDLORD']

        return user.role == 'LANDLORD'

    def has_object_permission(self, request, view, obj):

        user = request.user

        if user.is_superuser:
            return True

        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True

        return (
            user.role == 'LANDLORD'
            and obj.landlord == user
        )


class PropertyAPIView(viewsets.ModelViewSet):

    serializer_class = PropertySerializer

    permission_classes = [
        IsAuthenticated,
        PropertyPermission,
    ]

    def get_queryset(self):

        user = self.request.user

        if user.is_superuser:
            return Property.objects.all()

        if user.role == 'LANDLORD':
            return Property.objects.filter(landlord=user)

        if user.role == 'STUDENT':
            return Property.objects.filter(is_available=True)

        return Property.objects.none()

    def perform_create(self, serializer):

        serializer.save(landlord=self.request.user)


class PropertyImageAPIView(generics.CreateAPIView):

    serializer_class = PropertyImageSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        user = self.request.user

        if user.role != 'LANDLORD':
            raise PermissionDenied(
                'Only landlords can upload property photos.'
            )

        property_obj = get_object_or_404(
            Property,
            id=self.kwargs['property_id'],
            landlord=user
        )

        serializer.save(property=property_obj)


class PropertyVideoAPIView(generics.CreateAPIView):

    serializer_class = PropertyVideoSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        user = self.request.user

        if user.role != 'LANDLORD':
            raise PermissionDenied(
                'Only landlords can upload property videos.'
            )

        property_obj = get_object_or_404(
            Property,
            id=self.kwargs['property_id'],
            landlord=user
        )

        serializer.save(property=property_obj)


from django.db.models import Avg, Count

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework import status

from requests.models import PropertyRequest
from .models import PropertyRating


class PropertyRatingAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, property_id):

        user = request.user

        if user.role != 'STUDENT':
            raise PermissionDenied(
                'Only students can rate properties.'
            )

        property_obj = get_object_or_404(
            Property,
            id=property_id
        )

        accepted_viewing = PropertyRequest.objects.filter(
            student=user,
            property=property_obj,
            request_type=PropertyRequest.RequestType.VIEWING,
            status=PropertyRequest.Status.ACCEPTED
        ).exists()

        if not accepted_viewing:
            raise PermissionDenied(
                'You can only rate a property after your viewing request has been accepted.'
            )

        rating_value = request.data.get('rating')

        if str(rating_value) not in ['1', '2', '3', '4', '5']:
            raise ValidationError(
                'Rating must be between 1 and 5.'
            )

        rating, created = PropertyRating.objects.update_or_create(
            student=user,
            property=property_obj,
            defaults={
                'rating': int(rating_value)
            }
        )

        rating_data = PropertyRating.objects.filter(
            property=property_obj
        ).aggregate(
            average_rating=Avg('rating'),
            rating_count=Count('id')
        )

        return Response({
            'success': True,
            'rating': rating.rating,
            'average_rating': float(
                rating_data['average_rating'] or 0
            ),
            'rating_count': rating_data['rating_count']
        }, status=status.HTTP_200_OK)
