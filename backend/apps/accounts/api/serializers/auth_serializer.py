from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):

    #to not include password hash to serializer 
    password = serializers.CharField(write_only=True)

    class Meta:
      model = User
      fields = [
            "first_name", "last_name", "phone_number",
            "email", "password", "date_of_birth",
      ]
    # phone validation happened in the model

    def validate_password(self, value):
        try:
          validate_password(value)

        except ValidationError as e:
          raise serializers.ValidationError(e.message)

        return value


# for login we don't need custom serializers, just JWT built in serializer
class PhoneTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = 'phone_number'


class VerifyOTPSerializer(serializers.Serializer):
   code = serializers.CharField(max_length=6)



class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if attrs["new_password"] != attrs["confirm_password"]:
            raise serializers.ValidationError(
                {"confirm_password": "Passwords do not match."}
            )
        return attrs
    


from rest_framework import serializers


class VerifyOtpSerializer(serializers.Serializer):
    code = serializers.CharField(max_length=6)