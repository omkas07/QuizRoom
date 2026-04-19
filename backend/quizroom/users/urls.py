from django.urls import path
from .views import UserRegisterAPIView, user_detail
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenBlacklistView
)

urlpatterns = [
    path('register/', UserRegisterAPIView.as_view(), name = 'register'),
    path('login/', TokenObtainPairView.as_view(), name = 'token_obtain_pair'),
    path('login/refresh/', TokenRefreshView.as_view(), name = 'token_refresh'),
    path('logout/', TokenBlacklistView.as_view(), name = 'logout'),
    path('me/', user_detail, name='personal-info')
]