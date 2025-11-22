from django.db.models import Model, CASCADE, ForeignKey
from django.db.models.fields import PositiveIntegerField

from apps.models import Payment


class Order(Payment):
    user = ForeignKey('apps.User', on_delete=CASCADE, related_name='orders')

    @property
    def total_price(self):
        total = sum(item.sub_amount for item in self.order_items.all())
        return total


class OrderItem(Model):
    order = ForeignKey(Order, CASCADE, related_name='order_items', null=True)
    product = ForeignKey('apps.Product', CASCADE,
                         related_name='order_items')
    user = ForeignKey('apps.User', CASCADE, related_name='order_items')
    quantity = PositiveIntegerField(default=1)

    def __str__(self):
        return f"OrderItem {self.id} - {self.product.name} | User: {self.user.email}"

    @property
    def sub_amount(self):
        return self.quantity * self.product.price_out
