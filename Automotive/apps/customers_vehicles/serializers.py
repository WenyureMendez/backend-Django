from rest_framework import serializers
from .models import Customers, Vehicles

from rest_framework import serializers
from .models import Customers

class CustomerSerializer(serializers.ModelSerializer):
    # Campo calculado
    name = serializers.SerializerMethodField()

    class Meta:
        model = Customers
        fields = [
            'id',
            'first_name',
            'last_name',
            'phone',
            'email',
            'status',
            'name',   
        ]

    def get_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"


class VehicleSerializer(serializers.ModelSerializer):
    customer = serializers.PrimaryKeyRelatedField(
        queryset=Customers.objects.all(),
        write_only=True
    )

    customer_data = CustomerSerializer(source='customer', read_only=True)

    class Meta:
        model = Vehicles
        fields = [
            'id',
            'brand',
            'model',
            'plate',
            'status',
            'customer',      
            'customer_data',  
        ]
