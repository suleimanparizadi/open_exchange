from rest_framework import status, permissions, views
from rest_framework.response import Response

from apps.accounts.api.serializers import (
    auth_serializer,
    profile_serializer,
    contact_serializer,
)
from apps.accounts.services import (
    registration,
    auth_service,
    token,
)




class UserRegistrationView(views.APIView):
    permission_classes = [permissions.AllowAny]


    def post(self, request):
        serializer = auth_serializer.UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = registration.UserRegistration.registration(**serializer.validated_data)
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)

        user = result.data["user"]
        return Response(
            {
                "message": result.message,
                "token": token.generate_token(user),
                "user": profile_serializer.UserProfileSerializer(user).data,
            },
            status=status.HTTP_201_CREATED,
        )




class ProfileView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response(profile_serializer.UserProfileSerializer(request.user).data)


    def patch(self, request):
        serializer = profile_serializer.UserProfileSerializer(
            request.user, data=request.data, partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class ChangePasswordView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = auth_serializer.ChangePasswordSerializer.ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = auth_service.ChangePasswordService(request.user).change_password(
            old_password=serializer.validated_data["old_password"],
            new_password=serializer.validated_data["new_password"],
            confirm_password=serializer.validated_data["confirm_password"],
        )
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)

        return Response({"message": result.message}, status=status.HTTP_200_OK)


class SendPhoneOtpView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        result = registration.UserVerificationService.send_phone_otp(request.user)
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message}, status=status.HTTP_200_OK)


class SendEmailOtpView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        result = registration.UserVerificationService.send_email_otp(request.user)
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message}, status=status.HTTP_200_OK)


class VerifyPhoneOtpView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = auth_serializer.VerifyOtpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = registration.UserVerificationService.verify_phone(
            request.user, serializer.validated_data["code"]
        )
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message}, status=status.HTTP_200_OK)


class VerifyEmailOtpView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = auth_serializer.VerifyOtpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = registration.UserVerificationService.verify_email(
            request.user, serializer.validated_data["code"]
        )
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message},status=status.HTTP_200_OK)


class RequestPhoneChangeView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = contact_serializer.RequestPhoneChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = auth_service.ContactChangeService.request_phone_change(
            request.user,
            serializer.validated_data["current_password"],
            serializer.validated_data["new_phone_number"],
        )
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message},status=status.HTTP_200_OK)




class ConfirmPhoneChangeView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = contact_serializer.ConfirmPhoneChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = auth_service.ContactChangeService.confirm_phone_change(
            request.user,
            serializer.validated_data["new_phone_number"],
            serializer.validated_data["code"],
        )
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message}, status=status.HTTP_200_OK)




class RequestEmailChangeView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = contact_serializer.RequestEmailChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = auth_service.ContactChangeService.request_email_change(
            request.user,
            serializer.validated_data["current_password"],
            serializer.validated_data["new_email"],
        )
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message})


class ConfirmEmailChangeView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = contact_serializer.ConfirmEmailChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = auth_service.ContactChangeService.confirm_email_change(
            request.user,
            serializer.validated_data["new_email"],
            serializer.validated_data["code"],
        )
        if not result.success:
            return Response({"message": result.message}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": result.message},status=status.HTTP_200_OK)