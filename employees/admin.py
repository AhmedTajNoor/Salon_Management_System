from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'position', 'salary', 'status', 'hire_date')
    list_filter = ('position', 'status', 'hire_date')
    search_fields = ('user__username', 'name', 'email', 'phone')
    readonly_fields = ('created_at', 'updated_at', 'hire_date')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('user', 'name', 'email', 'phone')
        }),
        ('Employment Details', {
            'fields': ('position', 'salary', 'hire_date', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
