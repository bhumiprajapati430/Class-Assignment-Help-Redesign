from django.urls import path
from . import views
urlpatterns = [
    path("register/", views.register_placeholder, name="register"),
    path("login/", views.login_placeholder, name="login"),
]
