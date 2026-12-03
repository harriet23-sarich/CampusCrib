
from rest_framework import serializers

from .models import PropertyRequest


class PropertyRequestSerializer(serializers.ModelSerializer):

    student_username = serializers.CharField(
        source='student.username',
        read_only=True
    )

    property_title = serializers.CharField(
        source='property.title',
        read_only=True
    )

    class Meta:
        model = PropertyRequest

        fields = [
            'id',
            'student',
            'student_username',
            'property',
            'property_title',
            'request_type',
            'message',
            'status',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'student',
            'status',
            'created_at',
            'updated_at',
        ]
