from django.urls import path
from .views import (
    ServiceListView,
    ServiceCreateView,
    ServiceUpdateView,
    ServiceDeleteView
)

app_name = 'services'

urlpatterns = [
    path('', ServiceListView.as_view(), name='list'),
    path('add/', ServiceCreateView.as_view(), name='add'),
    path('<int:pk>/edit/', ServiceUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', ServiceDeleteView.as_view(), name='delete'),
]
