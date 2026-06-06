from django.views.generic import (
    CreateView,
    UpdateView,
    DeleteView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django_filters.views import FilterView
from django_filters import FilterSet, CharFilter
from .models import Employee
from .forms import EmployeeForm

class EmployeeFilter(FilterSet):
    name = CharFilter(
        field_name='name',
        lookup_expr='icontains'
    )

    class Meta:
        model = Employee
        fields = ['name', 'position', 'status']

class StaffOrSuperuserMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class SuperuserRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser

class EmployeeListView(StaffOrSuperuserMixin, FilterView):
    model = Employee
    template_name = "employees/list.html"
    context_object_name = "employees"
    filterset_class = EmployeeFilter
    paginate_by = 10

class EmployeeCreateView(SuperuserRequiredMixin, CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = "employees/form.html"
    success_url = reverse_lazy("employees:list")

class EmployeeUpdateView(SuperuserRequiredMixin, UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = "employees/form.html"
    success_url = reverse_lazy("employees:list")

class EmployeeDeleteView(SuperuserRequiredMixin, DeleteView):
    model = Employee
    template_name = "employees/delete.html"
    success_url = reverse_lazy("employees:list")
