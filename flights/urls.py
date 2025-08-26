from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_flight, name='register_flight'),
    path('list/', views.list_flights, name='list_flights'),
    path('stats/', views.flight_stats, name='flight_stats'),
    path('info/', views.info, name='info'),
    path('register_user/', views.RegisterView.as_view(), name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('simulator/', views.simulator, name='simulator'),
]
