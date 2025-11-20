from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Mechanics, Services
from .serializers import MechanicSerializer, ServiceSerializer


# Listar y crear mecánicos
class MechanicListCreateGenericAPIView(ListCreateAPIView):
    queryset = Mechanics.objects.all()
    serializer_class = MechanicSerializer


# Consultar, actualizar o eliminar un mecánico
class MechanicRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Mechanics.objects.all()
    serializer_class = MechanicSerializer


# Listar y crear servicios
class ServiceListCreateGenericAPIView(ListCreateAPIView):
    queryset = Services.objects.all()
    serializer_class = ServiceSerializer


# Consultar, actualizar o eliminar un servicio
class ServiceRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Services.objects.all()
    serializer_class = ServiceSerializer
