from django.views.generic import (
    CreateView,
    UpdateView,
    DeleteView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django_filters.views import FilterView
from django_filters import FilterSet, CharFilter, ChoiceFilter
from .models import Appointment
from .forms import AppointmentForm

class AppointmentFilter(FilterSet):
    customer = CharFilter(
        field_name='customer__name',
        lookup_expr='icontains'
    )
    status = ChoiceFilter(
        field_name='status',
        choices=Appointment.STATUS_CHOICES
    )

    class Meta:
        model = Appointment
        fields = ['customer', 'status']

class AppointmentAccessMixin(LoginRequiredMixin):
    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        if user.is_superuser or user.is_staff:
            return queryset
        if hasattr(user, 'customer_profile'):
            return queryset.filter(customer=user.customer_profile)
        return queryset.none()

class AppointmentListView(AppointmentAccessMixin, FilterView):
    model = Appointment
    template_name = "appointments/list.html"
    context_object_name = "appointments"
    filterset_class = AppointmentFilter
    paginate_by = 10

class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/form.html"
    success_url = reverse_lazy("appointments:list")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        user = self.request.user
        if not user.is_superuser and not user.is_staff:
            form.fields.pop('customer', None)
        return form

    def form_valid(self, form):
        user = self.request.user
        if not user.is_superuser and not user.is_staff:
            form.instance.customer = user.customer_profile
        return super().form_valid(form)

class AppointmentUpdateView(AppointmentAccessMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/form.html"
    success_url = reverse_lazy("appointments:list")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        user = self.request.user
        if not user.is_superuser and not user.is_staff:
            form.fields.pop('customer', None)
        return form

class AppointmentDeleteView(AppointmentAccessMixin, DeleteView):
    model = Appointment
    template_name = "appointments/delete.html"
    success_url = reverse_lazy("appointments:list")
