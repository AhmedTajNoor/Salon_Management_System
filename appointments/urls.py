from django.urls import path
from .views import (
    AppointmentListView,
    AppointmentCreateView,
    AppointmentUpdateView,
    AppointmentDeleteView
)

app_name = 'appointments'

urlpatterns = [
    path('', AppointmentListView.as_view(), name='list'),
    path('add/', AppointmentCreateView.as_view(), name='add'),
    path('<int:pk>/edit/', AppointmentUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', AppointmentDeleteView.as_view(), name='delete'),
]
