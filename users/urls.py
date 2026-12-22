from django.urls import path
from rest_framework import permissions
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .apps import UsersConfig as Config
from .views import UserCreateAPIView

app_name = Config.name

urlpatterns = [
    path('register/', UserCreateAPIView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(permission_classes=(permissions.AllowAny,)), name='login'),
    path('token/refresh/',
         TokenRefreshView.as_view(permission_classes=(permissions.AllowAny,)),
         name='token_refresh'),
]