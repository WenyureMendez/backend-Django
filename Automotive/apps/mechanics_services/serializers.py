from rest_framework import serializers
from .models import Mechanics, Services

class MechanicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mechanics
        fields = '__all__'

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Services
        fields = '__all__'
