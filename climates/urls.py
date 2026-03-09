# Autor: Keyla Guedez - 15091470
# Actividad sumativa III - Programación V
# Fecha: 10/03/26

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)
from .views import CityClimateViewSet

router = DefaultRouter()
router.register(r'climates', CityClimateViewSet, basename='climate')

urlpatterns = [
    path('', include(router.urls)),
    
    # Autenticación JWT 
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
]