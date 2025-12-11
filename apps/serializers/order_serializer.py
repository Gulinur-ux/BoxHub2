from rest_framework import serializers
from apps.models.order_model import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.SerializerMethodField()
    product_price = serializers.SerializerMethodField()
    sub_amount = serializers.ReadOnlyField()
    
    class Meta:
        model = OrderItem
        fields = [
            'id',
            'order',
            'user',
            'product_type',
            'product_id',
            'product_name',
            'product_price',
            'quantity',
            'sub_amount'
        ]
        read_only_fields = ['sub_amount']
    
    def get_product_name(self, obj):
        product = obj.get_product()
        if product:
            return getattr(product, 'name', 'Unknown')
        return 'Unknown'
    
    def get_product_price(self, obj):
        product = obj.get_product()
        if not product:
            return 0
        
        if obj.product_type == "coffee":
            return float(product.price)
        else:
            return float(product.price_discounted or product.price_out)

class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemSerializer(many=True, read_only=True)
    total_amount = serializers.ReadOnlyField()
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id',
            'user',
            'user_email',
            'created_at',
            'total_amount',
            'order_items'
        ]
        read_only_fields = ['created_at', 'total_amount']

class OrderCreateSerializer(serializers.ModelSerializer):
    """Yangi order yaratish uchun"""
    items = serializers.ListField(write_only=True, required=False)
    
    class Meta:
        model = Order
        fields = ['user', 'items']
    
    def create(self, validated_data):
        items_data = validated_data.pop('items', [])
        order = Order.objects.create(**validated_data)
        
        # Order items yaratish
        for item_data in items_data:
            OrderItem.objects.create(
                order=order,
                user=order.user,
                **item_data
            )
        
        return order

class OrderItemCreateSerializer(serializers.ModelSerializer):
    """Yangi order item yaratish uchun"""
    
    class Meta:
        model = OrderItem
        fields = [
            'order',
            'user',
            'product_type',
            'product_id',
            'quantity'
        ]