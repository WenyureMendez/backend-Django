from django.urls import path
from apps.customers_vehicles.views import home

urlpatterns = [
    path('inicio/', home, name='home_customers_vehicles'),
]
