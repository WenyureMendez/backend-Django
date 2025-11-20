
from rest_framework import serializers
from .models import Payments, Invoices
from apps.workorders.models import Workorders

# Serializer para GET de Invoices
class InvoiceSerializer(serializers.ModelSerializer):
    workorder = serializers.PrimaryKeyRelatedField(queryset=Workorders.objects.all())

    class Meta:
        model = Invoices
        fields = '__all__'
        depth = 1

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payments
        fields = "__all__"
        depth = 1 


class PaymentCreateSerializer(serializers.ModelSerializer):
    invoices = serializers.PrimaryKeyRelatedField(queryset=Invoices.objects.all())

    class Meta:
        model = Payments
        fields = "__all__"