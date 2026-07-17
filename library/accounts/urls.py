from django.urls import path
from django.contrib.auth import views as auth
from . import views

urlpatterns = [

    path("signup/", views.signup, name='signup'),
    path("login/", views.login, name='login'),
]