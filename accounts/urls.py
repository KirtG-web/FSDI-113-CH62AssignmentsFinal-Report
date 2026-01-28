from django.urls import path, include
from .views import CustomLoginView, CustomLogoutView, SignUpView

urlpatterns = [
    path("signup/", SignUpView.as_view(), name="signup"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),
    # Includes default password change/reset views
    path('', include('django.contrib.auth.urls')),
]






