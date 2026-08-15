from django.db import models
from common.models import TimeStampedModel

class Customer(TimeStampedModel):

    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    gst_number = models.CharField(max_length=30, blank=True)
    address = models.TextField()

    class Meta:
        db_table = "customers"

    def __str__(self):
        return self.name