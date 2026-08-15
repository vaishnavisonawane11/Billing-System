from django.contrib.auth.models import AbstractUser
from django.db import models
from common.models import UserRole


class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    role = models.CharField(
        max_length=20,
        choices=UserRole.choices,
        default=UserRole.STAFF
    )

    class Meta:
        db_table = "users"