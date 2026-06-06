from django.contrib import admin
from .models import Invoice

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'customer', 'final_amount', 'status', 'issue_date')
    list_filter = ('status', 'issue_date')
    search_fields = ('invoice_number', 'customer__name')
    readonly_fields = ('invoice_number', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Invoice Information', {
            'fields': ('invoice_number', 'customer', 'appointment')
        }),
        ('Amount Details', {
            'fields': ('subtotal', 'tax_rate', 'tax_amount', 'discount', 'total_amount', 'final_amount')
        }),
        ('Status & Dates', {
            'fields': ('status', 'issue_date', 'due_date', 'payment_date')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
