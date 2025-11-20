from django.db import models
from apps.customers_vehicles.models import Customers, Vehicles
from apps.mechanics_services.models import Mechanics
# Create your models here.

class Appointment(models.Model):
    appointment_date = models.DateField(help_text="Ingrese la fecha de la cita")
    reason = models.CharField(max_length=100, help_text="Ingrese la razón de la cita")
    customer = models.ForeignKey(Customers,on_delete=models.CASCADE,related_name='appointments',help_text="Seleccione el cliente")
    vehicle = models.ForeignKey(Vehicles,on_delete=models.CASCADE,related_name='appointments',help_text="Seleccione el vehículo")
    mechanic = models.ForeignKey(Mechanics,on_delete=models.CASCADE,related_name='appointments',help_text="Seleccione el mecánico asignado")

    def __str__(self):
        return self.reason

    class Meta:
        verbose_name = "appointment"
        verbose_name_plural = "appointments"


class Insurance(models.Model):
    company_name = models.CharField(max_length=100, help_text="Ingrese el nombre de la compañía de seguros")
    policy_number = models.CharField(max_length=50, unique=True, help_text="Ingrese el número de póliza")
    start_date = models.DateField(help_text="Ingrese la fecha de inicio del seguro")
    end_date = models.DateField(help_text="Ingrese la fecha de finalización del seguro")
    vehicle = models.OneToOneField(Vehicles,on_delete=models.CASCADE,related_name='insurance',help_text="Seleccione el vehículo asegurado")

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = "insurance"
        verbose_name_plural = "insurances"