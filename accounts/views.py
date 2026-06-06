from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from .forms import LoginForm, CustomerRegistrationForm

class UserLoginView(LoginView):
    form_class = LoginForm
    template_name = "accounts/login.html"


class CustomerRegisterView(FormView):
    template_name = "accounts/register.html"
    form_class = CustomerRegistrationForm
    success_url = reverse_lazy("accounts:login")

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


def user_logout(request):
    logout(request)
    return redirect("accounts:login")
