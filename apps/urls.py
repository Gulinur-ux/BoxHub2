from django.urls import path

from apps.views import ProductListCreateAPIView, CategoryListCreateAPIView, RegisterAPIView, LoginAPIView, \
    UserListAPIView

urlpatterns = [
    path('product/', ProductListCreateAPIView.as_view(), name='product'),
    path('category/', CategoryListCreateAPIView.as_view(), name='category'),
    path('user/list/', UserListAPIView.as_view(), name='user-list'),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),

]
