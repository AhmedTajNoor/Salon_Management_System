from django.urls import path
from .views import (
    InvoiceListView,
    InvoiceDetailView,
    InvoiceCreateView,
    InvoiceUpdateView,
    InvoiceDeleteView
)

app_name = 'billing'

urlpatterns = [
    path('', InvoiceListView.as_view(), name='list'),
    path('<int:pk>/', InvoiceDetailView.as_view(), name='detail'),
    path('add/', InvoiceCreateView.as_view(), name='add'),
    path('<int:pk>/edit/', InvoiceUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', InvoiceDeleteView.as_view(), name='delete'),
]
