from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.db import models
from .models import Flight
from .forms import CustomUserCreationForm, FlightForm

class RegisterView(CreateView):
    template_name = 'registration/register.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'

class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('home')

def home(request):
    return render(request, 'home.html')

@login_required
def register_flight(request):
    if request.method == 'POST':
        form = FlightForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('list_flights')
    else:
        form = FlightForm()
    return render(request, 'register_flight.html', {'form': form})

def list_flights(request):
    flights = Flight.objects.all().order_by('precio')
    return render(request, 'list_flights.html', {'flights': flights})

def flight_stats(request):
    nacionales = Flight.objects.filter(tipo='Nacional').count()
    internacionales = Flight.objects.filter(tipo='Internacional').count()
    promedio_nacionales = Flight.objects.filter(tipo='Nacional').aggregate(models.Avg('precio'))['precio__avg']
    return render(request, 'flight_stats.html', {'nacionales': nacionales, 'internacionales': internacionales, 'promedio_nacionales': promedio_nacionales})

def info(request):
    return render(request, 'info.html')

def simulator(request):
    flights = Flight.objects.all()
    return render(request, 'simulator.html', {'flights': flights})

def simulator(request):
    flights = Flight.objects.all()
    return render(request, 'simulator.html', {'flights': flights})
