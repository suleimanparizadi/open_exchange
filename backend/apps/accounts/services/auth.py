from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.validators import EmailValidator
from utils.service_result import ServiceResult
from utils.validators import phone_validator
from .otp_service import PhoneOTPService, EmailOTPService




User = get_user_model()


class LoginService:

    def __init__(self, phone_number, password):
        self.phone_number = phone_number
        self.password = password



    def login(self):

        try :
            user = User.objects.get(phone_number=self.phone_number)

        except User.DoesNotExist:
            return ServiceResult.fail(
                message="Invalid phone number or password",
                # for security matters
            )

        if not user.is_active:
            return ServiceResult.fail(
                message="user account has been deactivated",
                code="DEACTIVATED_USER"
            )

        if not user.check_password(self.password):
            return ServiceResult.fail(
                message="Invalid phone number or password"
            )

        return ServiceResult.success(
            message="You are logged in",
            data={'user':user}
        )




class ChangePasswordService:
    """
    Change password for authenticated users.
    User must provide old password for security.
    """
    
    def __init__(self, user):

        self.user = user


    
    def change_password(self, old_password, new_password, confirm_password):

        """
        Change password after validating old password.
        """

        if not self.user.check_password(old_password):
            return ServiceResult.fail(
                message="Current password is incorrect",
                code="INCORRECT_OLD_PASSWORD"
            )
        if new_password != confirm_password:
            return ServiceResult.fail(
                message="New passwords are not match",
                code="NOT_MATCHED"
            )
        if new_password == old_password:
            return ServiceResult.fail(
                message="New password must be different from current password.",
                code="SAME_PASSWORD"
            )

        self.user.set_password(new_password)
        self.user.save(update_fields=['password'])

        return ServiceResult.success(
            message="Password changed successfully"
        )





class ContactChangeService:



    def request_phone_change(self, new_phone_number):
        
        try:
            phone_validator(new_phone_number)

        except ValidationError as e:
            return ServiceResult.fail(
                message="".join(e.message),
                code="INVALID_PHONE_NUMBER"
            )

        if User.objects.filter(phone_number=new_phone_number).exists():
            return ServiceResult.fail(
                message="This phone number is already registered",
                code="PHONE_TAKEN"
            )

        result = PhoneOTPService(identifier=new_phone_number).create_otp()

        if not result.success:
            return result

        return ServiceResult.success(
            message="Verification code sent to the new number"
        )

    @staticmethod
    def confirm_change_phone_number(user, new_phone_number ,code):
        result = PhoneOTPService(identifier=new_phone_number).verify_code(code)
        if not result.success:
            return result
        user.phone_number = new_phone_number
        user.is_phone_verified = True
        user.save(update_fields=["phone_number", "is_phone_verified", "updated_at"])
        return ServiceResult.success(message="Phone verified successfully")

       

    def request_change_email(self, new_email):

        try:
            EmailValidator(new_email)

        except ValidationError as e:
            return ServiceResult.fail(
                message="".join(e.message),
                code="INVALID_EMAIL"
            )

        if User.objects.filter(email=new_email).exists():
            return ServiceResult.fail(
                message="This email is already registered",
                code="EMAIL_TAKEN"
            )

        result = EmailOTPService(identifier=new_email).create_otp()
        if not result.success:
            return result

        return ServiceResult.success(
            message="Verification code sent to the new email"
        )



    @staticmethod
    def confirm_change_phone_number(user, new_email ,code):
        result = PhoneOTPService(identifier=new_email).verify_code(code)
        if not result.success:
            return result
        user.email = new_email
        user.is_phone_verified = True
        user.save(update_fields=["email", "is_phone_verified", "updated_at"])
        return ServiceResult.success(message="Phone verified successfully")
