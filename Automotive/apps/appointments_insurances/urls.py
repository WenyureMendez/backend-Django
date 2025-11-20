from django.urls import path
from apps.appointments_insurances.views import home

urlpatterns = [
    path('inicio/', home, name='home_appointments_insurances'),
]
