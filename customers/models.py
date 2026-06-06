from django.conf import settings
from django.db import models
from django.core.validators import RegexValidator

class Customer(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='customer_profile'
    )

    phone_validator = RegexValidator(
        regex=r'^\d{11}$',
        message='Phone must be 11 digits'
    )

    name = models.CharField(
        max_length=100
    )

    phone = models.CharField(
        max_length=11,
        unique=True,
        validators=[phone_validator]
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        if self.user:
            return f"{self.user.username} ({self.name})"
        return self.name
