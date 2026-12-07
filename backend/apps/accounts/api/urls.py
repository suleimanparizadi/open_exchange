from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from apps.accounts.api.views import auth_views as views

urlpatterns = [
    # auth (Simple JWT)
    path("api/token/", TokenObtainPairView.as_view()),
    path("api/token/refresh/", TokenRefreshView.as_view()),

    # registration
    path("api/register/", views.RegisterView.as_view()),

    # profile
    path("api/profile/", views.ProfileView.as_view()),

    # password
    path("api/password/change/", views.ChangePasswordView.as_view()),

    # otp
    path("api/otp/phone/send/", views.SendPhoneOtpView.as_view()),
    path("api/otp/phone/verify/", views.VerifyPhoneOtpView.as_view()),
    path("api/otp/email/send/", views.SendEmailOtpView.as_view()),
    path("api/otp/email/verify/", views.VerifyEmailOtpView.as_view()),

    # contact change
    path("api/phone/change/request/", views.RequestPhoneChangeView.as_view()),
    path("api/phone/change/confirm/", views.ConfirmPhoneChangeView.as_view()),
    path("api/email/change/request/", views.RequestEmailChangeView.as_view()),
    path("api/email/change/confirm/", views.ConfirmEmailChangeView.as_view()),
]