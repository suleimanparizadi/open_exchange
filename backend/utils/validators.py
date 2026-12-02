from django.core.validators import RegexValidator



PHONE_REGEX = r"^09\d{9}$"
phone_validator = RegexValidator(PHONE_REGEX, "Phone number must be in format: 09xxxxxxxxx")

