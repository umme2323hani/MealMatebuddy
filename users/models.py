from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    USER_TYPE = (
        ('customer', 'Customer'),
        ('vendor', 'Vendor'),
    )

    user_type = models.CharField(max_length=10, choices=USER_TYPE)