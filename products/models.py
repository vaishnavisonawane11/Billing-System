from django.db import models
from common.models import TimeStampedModel
from common.models import ProductStatus, GSTPercentage


# Create your models here.
class Category(TimeStampedModel):

    name = models.CharField(max_length=100)

    class Meta:
        db_table = "categories"

    def __str__(self):
        return self.name

class Product(TimeStampedModel):

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name = models.CharField(max_length=200)

    barcode = models.CharField(
        max_length=50,
        unique=True
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=ProductStatus.choices,
        default=ProductStatus.AVAILABLE
    )

    gst = models.PositiveSmallIntegerField(
        choices=GSTPercentage.choices,
        default=GSTPercentage.EIGHTEEN
    )

    class Meta:
        db_table = "products"

    def __str__(self):
        return self.name