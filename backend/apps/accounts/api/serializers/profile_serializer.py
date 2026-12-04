from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError


User = get_user_model()


class UserProfileSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = [
            "phone_number", "first_name", "last_name", "email",
            "date_of_birth", "created_at", "last_login",
            "is_phone_verified", "is_email_verified",
        ]
        read_only_fields = ["phone_number", "email", "created_at", 
                            "last_login","is_phone_verified",
                              "is_email_verified",]
      

      

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)



    def validate(self, attrs):
        if attrs.get('new_password') != attrs.get('confirm_password'):
            raise ValidationError(
                {'confirm_password': "Passwords do not match."}
            )
        return attrs


class RequestPhoneChangeSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)
    new_phone_number = serializers.CharField(max_length=11)


class ConfirmPhoneChangeSerializer(serializers.Serializer):
    new_phone_number = serializers.CharField(max_length=11)
    code = serializers.CharField(max_length=6)



class RequestEmailChangeSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)
    new_email = serializers.EmailField(max_length=225)


class ConfirmEmailChangeSerializer(serializers.Serializer):
    new_email = serializers.EmailField(max_length=225)
    code = serializers.CharField(max_length=6)