
from django.contrib import admin
from django.urls import path, include
from blogapi.views import CreateUserView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path("blogapi/user/register/", CreateUserView.as_view(), name="register"),
    path("blogapi/token/", TokenObtainPairView.as_view(), name='get_token'),
    path("blogapi/token/refresh/", TokenRefreshView.as_view(), name='refresh_token'),
    path("blogapi-auth/", include('rest_framework.urls')),
    path("blogapi/", include("blogapi.urls"))
]
