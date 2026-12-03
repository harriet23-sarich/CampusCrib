
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import User
from .serializers import (
    StudentRegistrationSerializer,
    UserSerializer,
)


class StudentRegistrationAPIView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = StudentRegistrationSerializer

    permission_classes = [AllowAny]


class CurrentUserAPIView(generics.RetrieveAPIView):

    serializer_class = UserSerializer

    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
