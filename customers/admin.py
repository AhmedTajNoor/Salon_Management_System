from django.contrib import admin
from .models import Customer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'phone', 'email', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'name', 'phone', 'email')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('user', 'name', 'phone', 'email')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
