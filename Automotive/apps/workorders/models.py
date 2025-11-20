from django.db import models
from apps.customers_vehicles.models import Vehicles
from apps.mechanics_services.models import Mechanics, Services
from apps.spareparts.models import Spareparts


class Workorders(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activa'),
        ('INACTIVE', 'Inactiva'),
        ('FINISHED', 'Finalizada'),
    ]

    start_date = models.DateField(help_text="Ingrese la fecha de inicio de la orden")
    end_date = models.DateField(help_text="Ingrese la fecha de finalización de la orden")
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Seleccione el estado de la orden"
    )
    vehicle = models.ForeignKey(Vehicles, on_delete=models.CASCADE, related_name='workorders')
    mechanic = models.ForeignKey(Mechanics, on_delete=models.CASCADE, related_name='workorders')

    def __str__(self):
        return f"Workorder #{self.id} - {self.end_date}"

    class Meta:
        verbose_name = "workorder"
        verbose_name_plural = "workorders"


class WorkorderService(models.Model):
    workorder = models.ForeignKey(Workorders, on_delete=models.CASCADE, related_name='services')
    service = models.ForeignKey(Services, on_delete=models.CASCADE, related_name='workorders')

    def __str__(self):
        return f"{self.service}"

    class Meta:
        verbose_name = "workorderservice"
        verbose_name_plural = "workorderservices"


class WorkorderSparepart(models.Model):
    workorder = models.ForeignKey(Workorders, on_delete=models.CASCADE, related_name='spareparts')
    sparepart = models.ForeignKey(Spareparts, on_delete=models.CASCADE, related_name='workorders')
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.sparepart} x{self.quantity}"

    class Meta:
        verbose_name = "workordersparepart"
        verbose_name_plural = "workorderspareparts"
