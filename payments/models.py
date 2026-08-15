from django.db import models
from common.models import TimeStampedModel, PaymentMode, PaymentStatus
from invoices.models import Invoice

# Create your models here.
class Payment(TimeStampedModel):

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    transaction_id = models.CharField(
        max_length=200,
        blank=True
    )

    payment_mode = models.CharField(
        max_length=20,
        choices=PaymentMode.choices
    )

    status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING
    )

    class Meta:
        db_table = "payments"