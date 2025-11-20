from rest_framework import viewsets
from .models import Mechanics, Services
from .serializers import MechanicSerializer, ServiceSerializer

class MechanicViewSet(viewsets.ModelViewSet):
    queryset = Mechanics.objects.all()
    serializer_class = MechanicSerializer

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Services.objects.all()
    serializer_class = ServiceSerializer
