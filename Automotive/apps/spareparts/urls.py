from django.urls import path
from apps.spareparts.views import home

urlpatterns = [
    path('inicio/', home, name='home_spareparts'),
]
