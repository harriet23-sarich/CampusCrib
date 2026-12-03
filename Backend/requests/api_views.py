
from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import PropertyRequest
from .serializers import PropertyRequestSerializer
from properties.models import Property


class PropertyRequestListCreateAPIView(generics.ListCreateAPIView):

    serializer_class = PropertyRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        user = self.request.user

        if user.is_superuser:
            return PropertyRequest.objects.all()

        if user.role == 'STUDENT':
            return PropertyRequest.objects.filter(student=user)

        if user.role == 'LANDLORD':
            return PropertyRequest.objects.filter(
                property__landlord=user
            )

        return PropertyRequest.objects.none()

    def perform_create(self, serializer):

        user = self.request.user

        if user.role != 'STUDENT':
            raise PermissionDenied(
                'Only students can submit property requests.'
            )

        property_obj = serializer.validated_data['property']

        if not property_obj.is_available:
            raise ValidationError(
                'This property is currently unavailable.'
            )

        serializer.save(student=user)


class PropertyRequestManageAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        user = request.user

        property_request = get_object_or_404(
            PropertyRequest,
            pk=pk
        )

        new_status = request.data.get('status')

        if user.is_superuser:
            allowed_statuses = ['ACCEPTED', 'REJECTED', 'CANCELLED']

        elif user.role == 'LANDLORD':

            if property_request.property.landlord != user:
                raise PermissionDenied(
                    'You cannot manage another landlord\'s requests.'
                )

            allowed_statuses = ['ACCEPTED', 'REJECTED']

        elif user.role == 'STUDENT':

            if property_request.student != user:
                raise PermissionDenied(
                    'You cannot manage another student\'s request.'
                )

            allowed_statuses = ['CANCELLED']

        else:
            raise PermissionDenied(
                'You are not allowed to manage requests.'
            )

        if new_status not in allowed_statuses:
            raise ValidationError(
                'Invalid request status.'
            )

        if property_request.status != 'PENDING':
            raise ValidationError(
                'Only pending requests can be updated.'
            )

        property_request.status = new_status
        property_request.save()

        return Response(
            PropertyRequestSerializer(property_request).data,
            status=status.HTTP_200_OK
        )
