from django import forms
from .models import Invoice
from appointments.models import Appointment

class InvoiceForm(forms.ModelForm):

    class Meta:
        model = Invoice
        fields = [
            'customer',
            'appointment',
            'subtotal',
            'tax_rate',
            'discount',
            'status',
            'due_date',
            'notes'
        ]
        widgets = {
            'customer': forms.Select(attrs={
                'class': 'form-select'
            }),
            'appointment': forms.Select(attrs={
                'class': 'form-select'
            }),
            'subtotal': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subtotal',
                'step': '0.01'
            }),
            'tax_rate': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tax Rate (%)',
                'step': '0.01'
            }),
            'discount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Discount Amount',
                'step': '0.01'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Payment notes',
                'rows': 4
            }),
        }

    def clean_subtotal(self):
        subtotal = self.cleaned_data.get('subtotal')
        if subtotal and subtotal <= 0:
            raise forms.ValidationError("Subtotal must be greater than 0")
        return subtotal
