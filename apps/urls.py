from django.urls import path

from apps.views import ProductListCreateAPIView, CategoryListCreateAPIView, RegisterAPIView, LoginAPIView

urlpatterns = [
    path('product/', ProductListCreateAPIView.as_view(), name='product'),
    path('category/', CategoryListCreateAPIView.as_view(), name='category'),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),

]
