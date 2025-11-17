from django.urls import path

from apps.views import ProductListCreateAPIView, CategoryListCreateAPIView, RegisterView, LoginView

urlpatterns = [
    path('product/', ProductListCreateAPIView.as_view(), name='product'),
    path('category/', CategoryListCreateAPIView.as_view(), name='category'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),

]
