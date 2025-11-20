from django.http import HttpResponse
from rest_framework import viewsets
from .models import Workorders, WorkorderService, WorkorderSparepart
from .serializers import WorkOrderSerializer, WorkorderServiceSerializer, WorkorderSparepartSerializer

# Vista simple
def home(request):
    return HttpResponse("Bienvenidos a Technova - Aplicación Órdenes de Trabajo")

# ViewSets
class WorkOrderViewSet(viewsets.ModelViewSet):
    queryset = Workorders.objects.all()
    serializer_class = WorkOrderSerializer

class WorkorderServiceViewSet(viewsets.ModelViewSet):
    queryset = WorkorderService.objects.all()
    serializer_class = WorkorderServiceSerializer

class WorkorderSparepartViewSet(viewsets.ModelViewSet):
    queryset = WorkorderSparepart.objects.all()
    serializer_class = WorkorderSparepartSerializer
