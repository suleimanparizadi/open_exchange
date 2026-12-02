from rest_framework import serializers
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


class UserLoginSerializer(serializers.Serializer):
   phone_number = serializers.CharField(max_length=11)
   password = serializers.CharField(max_length=225)

   