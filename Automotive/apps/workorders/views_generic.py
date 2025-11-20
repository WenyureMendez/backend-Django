from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Workorders
from .serializers import WorkOrderSerializer


# Listar y crear órdenes de trabajo
class WorkOrderListCreateGenericAPIView(ListCreateAPIView):
    queryset = Workorders.objects.all()
    serializer_class = WorkOrderSerializer


# Consultar, actualizar o eliminar una orden de trabajo
class WorkOrderRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Workorders.objects.all()
    serializer_class = WorkOrderSerializer
