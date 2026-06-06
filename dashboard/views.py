from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from customers.models import Customer
from employees.models import Employee
from services.models import Service
from appointments.models import Appointment
from billing.models import Invoice

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Count statistics
        today = timezone.now().date()
        if self.request.user.is_superuser or self.request.user.is_staff:
            context['total_customers'] = Customer.objects.count()
            context['total_employees'] = Employee.objects.filter(status='active').count()
            context['total_services'] = Service.objects.filter(is_active=True).count()
            
            context['today_appointments'] = Appointment.objects.filter(
                appointment_date__date=today,
                status='scheduled'
            ).count()
            
            context['total_appointments'] = Appointment.objects.filter(
                status='completed'
            ).count()
            
            paid_invoices = Invoice.objects.filter(status='paid')
            context['total_revenue'] = paid_invoices.aggregate(
                total=Sum('final_amount')
            )['total'] or 0
            
            context['recent_appointments'] = Appointment.objects.select_related(
                'customer', 'service', 'employee'
            ).order_by('-appointment_date')[:5]
            
            context['recent_invoices'] = Invoice.objects.select_related(
                'customer'
            ).order_by('-issue_date')[:5]
        else:
            customer_profile = getattr(self.request.user, 'customer_profile', None)
            context['total_customers'] = 1 if customer_profile else 0
            context['total_employees'] = Employee.objects.filter(status='active').count()
            context['total_services'] = Service.objects.filter(is_active=True).count()
            
            context['today_appointments'] = Appointment.objects.filter(
                customer=customer_profile,
                appointment_date__date=today,
                status='scheduled'
            ).count() if customer_profile else 0
            
            context['total_appointments'] = Appointment.objects.filter(
                customer=customer_profile,
                status='completed'
            ).count() if customer_profile else 0
            
            paid_invoices = Invoice.objects.filter(
                customer=customer_profile,
                status='paid'
            ) if customer_profile else Invoice.objects.none()
            context['total_revenue'] = paid_invoices.aggregate(
                total=Sum('final_amount')
            )['total'] or 0
            
            context['recent_appointments'] = Appointment.objects.select_related(
                'service', 'employee'
            ).filter(customer=customer_profile).order_by('-appointment_date')[:5] if customer_profile else Appointment.objects.none()
            
            context['recent_invoices'] = Invoice.objects.filter(
                customer=customer_profile
            ).order_by('-issue_date')[:5] if customer_profile else Invoice.objects.none()
        
        return context
