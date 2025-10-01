from django.urls import path
from . import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
# from .views import HotelDetailView


# from .views import LoginAPI

urlpatterns = [
    
    path('auth/' , views.CreateAPIView.as_view() , name="create_view"  ),
    path('auth/' , views.DeleteUpdateAPIView.as_view() , name="create_view"  ),

    # path('api/register/',views.LoginAPI.as_view()),

    # path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # path('api/hotels/<int:pk>/', HotelDetailView.as_view(), name='hotel-detail'),

]
