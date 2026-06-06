from django.conf import settings
from django.db import models
from django.core.validators import RegexValidator, MinValueValidator
from decimal import Decimal

class Employee(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='employee_profile'
    )

    POSITION_CHOICES = (
        ('manager', 'Manager'),
        ('stylist', 'Stylist'),
        ('receptionist', 'Receptionist'),
        ('assistant', 'Assistant'),
    )

    STATUS_CHOICES = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('on_leave', 'On Leave'),
    )

    phone_validator = RegexValidator(
        regex=r'^\d{11}$',
        message='Phone must be 11 digits'
    )

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        unique=True
    )

    phone = models.CharField(
        max_length=11,
        validators=[phone_validator]
    )

    position = models.CharField(
        max_length=20,
        choices=POSITION_CHOICES,
        default='assistant'
    )

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))]
    )

    hire_date = models.DateField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-hire_date']
        verbose_name_plural = "Employees"

    def __str__(self):
        if self.user:
            return f"{self.user.username} ({self.get_position_display()})"
        return f"{self.name} ({self.get_position_display()})"
