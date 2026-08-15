from django.db import models
from products.models import Product
from common.models import TimeStampedModel, StockType

# Create your models here.
class Inventory(TimeStampedModel):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=0)

    transaction_type = models.CharField(
        max_length=20,
        choices=StockType.choices
    )

    class Meta:
        db_table = "inventory"