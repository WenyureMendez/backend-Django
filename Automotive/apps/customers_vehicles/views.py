from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):     
    return HttpResponse("Bienvenidos a Technova - Aplicación Clientes y Vehículos")
