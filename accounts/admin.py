from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from employees.models import Employee
from customers.models import Customer

admin.site.site_header = "Salon Management System"
admin.site.site_title = "Admin Portal"
admin.site.index_title = "Welcome to Salon Management System"


class EmployeeInline(admin.StackedInline):
    model = Employee
    can_delete = False
    verbose_name_plural = "Employee Profile"
    fk_name = "user"
    extra = 0


class CustomerInline(admin.StackedInline):
    model = Customer
    can_delete = False
    verbose_name_plural = "Customer Profile"
    fk_name = "user"
    extra = 0


admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = (EmployeeInline, CustomerInline)
