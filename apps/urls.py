from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.views import (
    ProductListCreateAPIView, 
    CategoryListCreateAPIView, 
    RegisterAPIView, 
    LoginAPIView,
    UserListAPIView, 
    CoffeeAndTeaListCreateAPIView,
    OrderViewSet,  # ← QO'SHING
    OrderItemViewSet  # ← QO'SHING
)

# Router yaratish
router = DefaultRouter()
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'order-items', OrderItemViewSet, basename='orderitem')

urlpatterns = [
    path('product/', ProductListCreateAPIView.as_view(), name='product'),
    path('category/', CategoryListCreateAPIView.as_view(), name='category'),
    path('coffee/tea/', CoffeeAndTeaListCreateAPIView.as_view(), name='coffee_and_tea'),
    path('user/list/', UserListAPIView.as_view(), name='user-list'),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
      path('', include(router.urls)),
]
