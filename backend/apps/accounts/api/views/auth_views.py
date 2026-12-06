from rest_framework import status, permissions, views
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from apps.accounts.api.serializers import auth_serializer, profile_serializer




User = get_user_model()


class UserRegistrationView(views.APIView):
    permission_classes = [permissions.AllowAny]


    def post(self, request):
        serializer = auth_serializer.UserRegistrationSerializer
        serializer.is_valid(raise_exception=True)

        
