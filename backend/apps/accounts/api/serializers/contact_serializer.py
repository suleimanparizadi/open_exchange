from rest_framework import serializers
from utils import validators


class RequestPhoneChangeSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)
    new_phone_number = serializers.CharField(
        max_length=11, validators=[validators.phone_validator]
    )


class ConfirmPhoneChangeSerializer(serializers.Serializer):
    new_phone_number = serializers.CharField(
        max_length=11, validators=[validators.phone_validator]
    )
    code = serializers.CharField(max_length=6)


class RequestEmailChangeSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)
    new_email = serializers.EmailField(max_length=225)


class ConfirmEmailChangeSerializer(serializers.Serializer):
    new_email = serializers.EmailField(max_length=225)
    code = serializers.CharField(max_length=6)