from django import forms
from .models import Appointment
from django.utils import timezone
from datetime import datetime

class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment
        fields = [
            'customer',
            'employee',
            'service',
            'appointment_date',
            'status',
            'notes'
        ]
        widgets = {
            'customer': forms.Select(attrs={
                'class': 'form-select'
            }),
            'employee': forms.Select(attrs={
                'class': 'form-select'
            }),
            'service': forms.Select(attrs={
                'class': 'form-select'
            }),
            'appointment_date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Additional notes',
                'rows': 4
            }),
        }

    def clean_appointment_date(self):
        appointment_date = self.cleaned_data.get('appointment_date')
        if appointment_date and appointment_date < timezone.now():
            raise forms.ValidationError("Appointment date cannot be in the past")
        return appointment_date
