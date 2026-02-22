from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import LoginView, UserCreateView, UserListView

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("users/", UserListView.as_view(), name="user-list"),
    path("users/create/", UserCreateView.as_view(), name="user-create"),
]
