# pages/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views  # import your views

urlpatterns = [
    # Pages
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),

    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='registration/logout.html'), name='logout'),
    path('signup/', views.signup_view, name='signup'),

    # Password change flow
    path('password-change/', auth_views.PasswordChangeView.as_view(
        template_name='registration/password_change_form.html'
    ), name='password_change'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(
        template_name='registration/password_change_done.html'
    ), name='password_change_done'),
]



