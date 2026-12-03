
from rest_framework import serializers

from .models import (
    Property,
    PropertyImage,
    PropertyVideo,
    PropertyRating,
)


class PropertyImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = PropertyImage

        fields = [
            'id',
            'image',
            'uploaded_at',
        ]

        read_only_fields = ['id', 'uploaded_at']


class PropertyVideoSerializer(serializers.ModelSerializer):

    class Meta:
        model = PropertyVideo

        fields = [
            'id',
            'video',
            'uploaded_at',
        ]

        read_only_fields = ['id', 'uploaded_at']


class PropertyRatingSerializer(serializers.ModelSerializer):

    student_username = serializers.CharField(
        source='student.username',
        read_only=True
    )

    class Meta:
        model = PropertyRating

        fields = [
            'id',
            'student',
            'student_username',
            'property',
            'rating',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'student',
            'created_at',
            'updated_at',
        ]

    def validate_rating(self, value):

        if value < 1 or value > 5:
            raise serializers.ValidationError(
                'Rating must be between 1 and 5.'
            )

        return value


class PropertySerializer(serializers.ModelSerializer):

    images = PropertyImageSerializer(
        many=True,
        read_only=True
    )

    videos = PropertyVideoSerializer(
        many=True,
        read_only=True
    )

    ratings = PropertyRatingSerializer(
        many=True,
        read_only=True
    )

    landlord_username = serializers.CharField(
        source='landlord.username',
        read_only=True
    )

    class Meta:
        model = Property

        fields = [
            'id',
            'landlord',
            'landlord_username',
            'title',
            'description',
            'location',
            'rent',
            'house_type',
            'bedrooms',
            'number_of_beds',
            'amenities',
            'is_available',
            'images',
            'videos',
            'ratings',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'landlord',
            'created_at',
            'updated_at',
        ]
