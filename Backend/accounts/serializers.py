
from rest_framework import serializers
from .models import User


class StudentRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    confirm_password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User

        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'password',
            'confirm_password',
        ]

    def validate(self, data):

        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'Passwords do not match.'
            })

        return data

    def create(self, validated_data):

        validated_data.pop('confirm_password')

        user = User.objects.create_user(
            **validated_data,
            role='STUDENT'
        )

        return user


class UserSerializer(serializers.ModelSerializer):

    is_superuser = serializers.BooleanField(read_only=True)

    class Meta:
        model = User

        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'role',
            'is_superuser',
        ]

        read_only_fields = ['id', 'role', 'is_superuser']


