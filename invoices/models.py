from django.db import models
from customers.models import Customer
from common.models import TimeStampedModel, InvoiceStatus, GSTPercentage
from products.models import Product


# Create your models here.
class Invoice(TimeStampedModel):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE
    )

    invoice_number = models.CharField(
        max_length=50,
        unique=True
    )

    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    gst = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    grand_total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        default="Pending"
    )

    class Meta:
        db_table = "invoice"


class InvoiceItem(models.Model):

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    gst = models.PositiveSmallIntegerField(
        choices=GSTPercentage.choices,
        default=GSTPercentage.EIGHTEEN
    )

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=InvoiceStatus.choices,
        default=InvoiceStatus.DRAFT
    )

    class Meta:
        db_table = "invoice_items"