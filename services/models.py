from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Service(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )

    duration = models.IntegerField(
        help_text="Duration in minutes"
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['name']
        verbose_name_plural = "Services"

    def __str__(self):
        return f"{self.name} - BDT {self.price}"
