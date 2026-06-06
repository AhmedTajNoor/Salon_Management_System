from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django_filters.views import FilterView
from django_filters import FilterSet, CharFilter, BooleanFilter
from .models import Service
from .forms import ServiceForm

class ServiceFilter(FilterSet):
    name = CharFilter(
        field_name='name',
        lookup_expr='icontains'
    )
    is_active = BooleanFilter(
        field_name='is_active'
    )

    class Meta:
        model = Service
        fields = ['name', 'is_active']

class ServiceListView(LoginRequiredMixin, FilterView):
    model = Service
    template_name = "services/list.html"
    context_object_name = "services"
    filterset_class = ServiceFilter
    paginate_by = 10

class ServiceCreateView(LoginRequiredMixin, CreateView):
    model = Service
    form_class = ServiceForm
    template_name = "services/form.html"
    success_url = reverse_lazy("services:list")

class ServiceUpdateView(LoginRequiredMixin, UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = "services/form.html"
    success_url = reverse_lazy("services:list")

class ServiceDeleteView(LoginRequiredMixin, DeleteView):
    model = Service
    template_name = "services/delete.html"
    success_url = reverse_lazy("services:list")
