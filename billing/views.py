from django.views.generic import (
    CreateView,
    UpdateView,
    DeleteView,
    DetailView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django_filters.views import FilterView
from django_filters import FilterSet, CharFilter, ChoiceFilter
from .models import Invoice
from .forms import InvoiceForm

class InvoiceFilter(FilterSet):
    customer = CharFilter(
        field_name='customer__name',
        lookup_expr='icontains'
    )
    status = ChoiceFilter(
        field_name='status',
        choices=Invoice.STATUS_CHOICES
    )

    class Meta:
        model = Invoice
        fields = ['customer', 'status']

class StaffOrSuperuserMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class InvoiceAccessMixin(LoginRequiredMixin):
    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        if user.is_superuser or user.is_staff:
            return queryset
        if hasattr(user, 'customer_profile'):
            return queryset.filter(customer=user.customer_profile)
        return queryset.none()

class InvoiceListView(InvoiceAccessMixin, FilterView):
    model = Invoice
    template_name = "billing/list.html"
    context_object_name = "invoices"
    filterset_class = InvoiceFilter
    paginate_by = 10

class InvoiceDetailView(InvoiceAccessMixin, DetailView):
    model = Invoice
    template_name = "billing/detail.html"
    context_object_name = "invoice"

class InvoiceCreateView(StaffOrSuperuserMixin, CreateView):
    model = Invoice
    form_class = InvoiceForm
    template_name = "billing/form.html"
    success_url = reverse_lazy("billing:list")

class InvoiceUpdateView(StaffOrSuperuserMixin, UpdateView):
    model = Invoice
    form_class = InvoiceForm
    template_name = "billing/form.html"
    success_url = reverse_lazy("billing:list")

class InvoiceDeleteView(StaffOrSuperuserMixin, DeleteView):
    model = Invoice
    template_name = "billing/delete.html"
    success_url = reverse_lazy("billing:list")
