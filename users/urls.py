"""Defines URL patterns for users"""

from django.urls import path, include
from .import views

app_name = 'users'
urlpatterns = [
    # Include default auth urls.
    path('',include('django.contrib.auth.urls')),
    # Path for login page
    path('login_user/', views.login_user, name = 'login'),
    # Registration page.
    path('logout_user/', views.logout_user, name = 'logout'),
    path('register/', views.register, name='register'),
    ]
