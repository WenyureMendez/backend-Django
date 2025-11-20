from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Invoices, Payments
from .serializers import InvoiceSerializer, PaymentSerializer


# Listar y crear facturas
class InvoiceListCreateGenericAPIView(ListCreateAPIView):
    queryset = Invoices.objects.all()
    serializer_class = InvoiceSerializer


# Consultar, actualizar o eliminar una factura
class InvoiceRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Invoices.objects.all()
    serializer_class = InvoiceSerializer


# Listar y crear pagos
class PaymentListCreateGenericAPIView(ListCreateAPIView):
    queryset = Payments.objects.all()
    serializer_class = PaymentSerializer


# Consultar, actualizar o eliminar un pago
class PaymentRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Payments.objects.all()
    serializer_class = PaymentSerializer
