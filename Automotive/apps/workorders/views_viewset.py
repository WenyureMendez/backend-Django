from rest_framework.viewsets import ModelViewSet

from .models import Workorders, WorkorderService, WorkorderSparepart
from .serializers import (
    WorkOrderSerializer,
    WorkOrderCreateSerializer,
    WorkorderServiceSerializer,
    WorkorderServiceDetailSerializer,
    WorkorderSparepartCreateSerializer,
    WorkorderSparepartDetailSerializer
)


# ============================================================
#                 ORDENES DE TRABAJO
# ============================================================
class WorkOrderViewSet(ModelViewSet):
    queryset = Workorders.objects.all()

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return WorkOrderCreateSerializer
        return WorkOrderSerializer


# ============================================================
#             SERVICIOS ASOCIADOS A UNA ORDEN
# ============================================================
class WorkorderServiceViewSet(ModelViewSet):
    queryset = WorkorderService.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return WorkorderServiceDetailSerializer
        return WorkorderServiceSerializer


# ============================================================
#            REPUESTOS ASOCIADOS A UNA ORDEN
# ============================================================
class WorkorderSparepartViewSet(ModelViewSet):
    queryset = WorkorderSparepart.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return WorkorderSparepartDetailSerializer
        return WorkorderSparepartCreateSerializer
