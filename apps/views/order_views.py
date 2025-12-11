from rest_framework import viewsets, status
from rest_framework.response import Response

from apps.models.order_model import Order, OrderItem
from apps.serializers.order_serializer import (
    OrderSerializer, 
    OrderCreateSerializer,
    OrderItemSerializer,
    OrderItemCreateSerializer
)


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all().prefetch_related('order_items').order_by('-created_at')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save()
        
        response_serializer = OrderSerializer(order)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)


class OrderItemViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return OrderItemCreateSerializer
        return OrderItemSerializer