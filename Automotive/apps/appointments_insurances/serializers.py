from rest_framework import serializers

from apps.customers_vehicles.models import Vehicles
from .models import Appointment, Insurance


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__'
        depth = 1


class AppointmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__'


class InsuranceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Insurance
        fields = '__all__'
        depth = 1


class InsuranceCreateSerializer(serializers.ModelSerializer):
    vehicle = serializers.PrimaryKeyRelatedField(queryset=Vehicles.objects.all())

    class Meta:
        model = Insurance
        fields = '__all__'


