from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Customers, Vehicles
from .serializers import CustomerSerializer, VehicleSerializer


# Listar y crear clientes
class CustomerListCreateGenericAPIView(ListCreateAPIView):
    queryset = Customers.objects.all()
    serializer_class = CustomerSerializer


# Consultar, actualizar o eliminar un cliente
class CustomerRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Customers.objects.all()
    serializer_class = CustomerSerializer


# Listar y crear vehículos
class VehicleListCreateGenericAPIView(ListCreateAPIView):
    queryset = Vehicles.objects.all()
    serializer_class = VehicleSerializer


# Consultar, actualizar o eliminar un vehículo
class VehicleRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Vehicles.objects.all()
    serializer_class = VehicleSerializer
