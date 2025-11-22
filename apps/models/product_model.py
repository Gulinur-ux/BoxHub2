from django.core.exceptions import ValidationError
from django.db.models import CharField, ForeignKey, CASCADE, DecimalField, ImageField, \
    IntegerField, TextChoices
from django_ckeditor_5.fields import CKEditor5Field

from apps.models import SlugBasedModel


class Category(SlugBasedModel):
    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.name


class CoffeeAndTea(SlugBasedModel):
    class SIZES(TextChoices):
        SIZE_200 = "200", "200 ml"
        SIZE_300 = "300", "300 ml"
        SIZE_400 = "400", "400 ml"
        SIZE_500 = "500", "500 ml"
        SIZE_700 = "700", "700 ml"

    class SIZE_HOT_DOG(TextChoices):
        HOT_DOG_1 = "1", "1"
        HOT_DOG_2 = "2", "2"

    name = CharField(max_length=255)
    size = CharField(max_length=255, choices=SIZES.choices, null=True, blank=True)
    size_hot_dog = CharField(max_length=255, choices=SIZE_HOT_DOG.choices,
                             default=SIZE_HOT_DOG.HOT_DOG_1, null=True,
                             blank=True)
    price = IntegerField(default=0)
    description = CKEditor5Field()
    image = ImageField(upload_to='coffee/image/', null=True, blank=True)
    category = ForeignKey('apps.Category', CASCADE)

    class Meta:
        verbose_name = "Coffee & Tea"
        verbose_name_plural = "Coffee & Tea"

    def __str__(self):
        return self.name


class Product(SlugBasedModel):
    category = ForeignKey('apps.Category', CASCADE, related_name='products')
    quantity = DecimalField(decimal_places=2, max_digits=10)
    price_in = DecimalField(max_digits=12, decimal_places=2, help_text="Kelish narxi (so‘mda)")
    price_out = DecimalField(max_digits=12, decimal_places=2, help_text="Sotish narxi (so‘mda)")
    image = ImageField(upload_to='products/', blank=True, null=True)
    description = CKEditor5Field()
    price_discounted = DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True,
        help_text="Agar chegirma bo‘lsa, bu narxni kiriting (so‘mda)"
    )

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

    def __str__(self):
        return f"{self.name} ({self.category.name})"

    def clean(self):
        if self.price_discounted is not None:
            profit = self.price_out - self.price_in
            if self.price_discounted > profit:
                raise ValidationError({
                    'price_discounted': f"Chegirma narxi kelish narxidan ({profit}) kata bo‘la olmaydi!"
                })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
