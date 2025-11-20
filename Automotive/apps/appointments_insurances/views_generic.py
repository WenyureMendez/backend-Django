from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Appointment, Insurance
from .serializers import AppointmentSerializer, InsuranceSerializer, InsuranceCreateSerializer

# Listar y crear citas
class AppointmentListCreateGenericAPIView(ListCreateAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer


# Consultar, actualizar o eliminar una cita
class AppointmentRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer


# Listar y crear seguros
class InsuranceListCreateGenericAPIView(ListCreateAPIView):
    queryset = Insurance.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return InsuranceCreateSerializer  # Para POST usamos el serializer que acepta vehicle como ID
        return InsuranceSerializer  # Para GET usamos el serializer expandido


# Consultar, actualizar o eliminar un seguro
class InsuranceRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Insurance.objects.all()

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return InsuranceCreateSerializer  # Para PUT/PATCH usamos el serializer que acepta vehicle como ID
        return InsuranceSerializer  # Para GET usamos el serializer expandido
