from rest_framework import viewsets
from .models import Invoices, Payments
from .serializers import InvoiceSerializer, PaymentSerializer, PaymentCreateSerializer

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoices.objects.all()
    serializer_class = InvoiceSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payments.objects.all()

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return PaymentCreateSerializer
        return PaymentSerializer
