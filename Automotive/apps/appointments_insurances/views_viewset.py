from rest_framework import viewsets
from .models import Appointment, Insurance
from .serializers import (
    AppointmentSerializer,
    AppointmentCreateSerializer,
    InsuranceSerializer,
    InsuranceCreateSerializer
)

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return AppointmentCreateSerializer
        return AppointmentSerializer


class InsuranceViewSet(viewsets.ModelViewSet):
    queryset = Insurance.objects.all()

    def get_serializer_class(self):
        # Para POST/PUT usamos el serializer que recibe vehicle como ID
        if self.action in ['create', 'update', 'partial_update']:
            return InsuranceCreateSerializer
        # Para GET usamos el serializer que expande el vehicle completo
        return InsuranceSerializer
