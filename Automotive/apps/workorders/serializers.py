from rest_framework import serializers

# Modelos principales
from .models import Workorders, WorkorderService, WorkorderSparepart
from apps.spareparts.models import Spareparts
from apps.mechanics_services.models import Services

# Serializers externos
from apps.customers_vehicles.serializers import VehicleSerializer
from apps.mechanics_services.serializers import MechanicSerializer, ServiceSerializer
from apps.spareparts.serializers import SparepartSerializer


# ============================================================
#          ORDEN DE TRABAJO (DETALLADO)
# ============================================================
class WorkOrderSerializer(serializers.ModelSerializer):
    vehicle = VehicleSerializer(read_only=True)
    mechanic = MechanicSerializer(read_only=True)

    class Meta:
        model = Workorders
        fields = '__all__'


# ============================================================
#           ORDEN DE TRABAJO (CREAR / EDITAR)
# ============================================================
class WorkOrderCreateSerializer(serializers.ModelSerializer):
    vehicle_id = serializers.PrimaryKeyRelatedField(
        source='vehicle',
        queryset=Workorders._meta.get_field('vehicle').remote_field.model.objects.all()
    )
    mechanic_id = serializers.PrimaryKeyRelatedField(
        source='mechanic',
        queryset=Workorders._meta.get_field('mechanic').remote_field.model.objects.all()
    )

    class Meta:
        model = Workorders
        fields = [
            'start_date',
            'end_date',
            'status',
            'vehicle_id',
            'mechanic_id'
        ]


# ============================================================
#              SERVICIOS ASOCIADOS (CREAR / EDITAR)
# ============================================================
class WorkorderServiceSerializer(serializers.ModelSerializer):
    workorder = serializers.PrimaryKeyRelatedField(queryset=Workorders.objects.all())
    service = serializers.PrimaryKeyRelatedField(queryset=Services.objects.all())

    class Meta:
        model = WorkorderService
        fields = '__all__'


# ============================================================
#           SERVICIOS ASOCIADOS (DETALLADO)
# ============================================================
class WorkorderServiceDetailSerializer(serializers.ModelSerializer):
    workorder = WorkOrderSerializer(read_only=True)
    service = ServiceSerializer(read_only=True)

    class Meta:
        model = WorkorderService
        fields = '__all__'


# ============================================================
#          REPUESTOS ASOCIADOS (CREAR / EDITAR)
# ============================================================
class WorkorderSparepartCreateSerializer(serializers.ModelSerializer):
    # Angular envía "workorder": 1, así que está bien
    workorder = serializers.PrimaryKeyRelatedField(queryset=Workorders.objects.all())

    # Cambiamos sparepart_id por sparepart para que coincida con Angular
    sparepart = serializers.PrimaryKeyRelatedField(
        queryset=Spareparts.objects.all()
    )

    class Meta:
        model = WorkorderSparepart
        fields = ['id', 'workorder', 'sparepart', 'quantity']



# ============================================================
#           REPUESTOS ASOCIADOS (DETALLADO)
# ============================================================
class WorkorderSparepartDetailSerializer(serializers.ModelSerializer):
    workorder = WorkOrderSerializer(read_only=True)
    sparepart = SparepartSerializer(read_only=True)

    class Meta:
        model = WorkorderSparepart
        fields = '__all__'
