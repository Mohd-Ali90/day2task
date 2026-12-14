from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView, ListView , DetailView, UpdateView, DeleteView
from .models import Day , Task , Note
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  # or your home

def homepage(request):
    return render(request, "homepage.html")

class DayListView(LoginRequiredMixin,ListView):
    model=Day
    template_name='day_list.html'
    context_object_name='days'