from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import LoginForm

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html", authentication_form=LoginForm), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
    path("manage/", views.user_list, name="user_list"),
    path("manage/new/", views.user_create, name="user_create"),
    path("manage/<int:user_id>/edit/", views.user_edit, name="user_edit"),
]
