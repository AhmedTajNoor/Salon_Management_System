from django.views.generic import (
    CreateView,
    UpdateView,
    DeleteView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django_filters.views import FilterView
from django_filters import FilterSet, CharFilter
from .models import Customer
from .forms import CustomerForm

class CustomerFilter(FilterSet):
    name = CharFilter(
        field_name='name',
        lookup_expr='icontains'
    )

    class Meta:
        model = Customer
        fields = ['name']

class StaffOrSuperuserMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class SuperuserRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser

class CustomerListView(SuperuserRequiredMixin, FilterView):
    model = Customer
    template_name = "customers/list.html"
    context_object_name = "customers"
    filterset_class = CustomerFilter
    paginate_by = 10

class CustomerCreateView(StaffOrSuperuserMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = "customers/form.html"
    success_url = reverse_lazy("customers:list")

class CustomerUpdateView(SuperuserRequiredMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = "customers/form.html"
    success_url = reverse_lazy("customers:list")

class CustomerDeleteView(SuperuserRequiredMixin, DeleteView):
    model = Customer
    template_name = "customers/delete.html"
    success_url = reverse_lazy("customers:list")
