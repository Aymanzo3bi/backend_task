from django.urls import path
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)
from .views import RegisterView, UserListView, UserDetailView, CustomTokenObtainPairView, MeView

urlpatterns = [
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', RegisterView.as_view(), name='auth_register'),
    path('users/', UserListView.as_view(), name='users_list'),
    path('users/me/', MeView.as_view(), name='user_me'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user_detail'),
]