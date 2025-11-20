from django.urls import path
from apps.mechanics_services.views import home

urlpatterns = [
    path('inicio/', home, name='home_mechanics_services'),
]
