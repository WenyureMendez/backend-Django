from django.db import models

# Create your models here.
class Customers(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]

    first_name = models.CharField(max_length=100, help_text="Ingrese el nombre del cliente")
    last_name = models.CharField(max_length=100, help_text="Ingrese el apellido del cliente")
    phone = models.CharField(max_length=12, help_text="Ingrese el teléfono del cliente")
    email = models.EmailField(max_length=100, unique=True, help_text="Ingrese el correo del cliente")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado del cliente"
    )

    def __str__(self):
        return self.first_name

    class Meta:
        verbose_name = "customer"
        verbose_name_plural = "customers"


class Vehicles(models.Model):
    STATUS_CHOICES = [
        ('AVAILABLE', 'Disponible'),
        ('IN_REPAIR', 'En reparación'),
        ('INACTIVE', 'Inactivo'),
    ]

    brand = models.CharField(max_length=100, help_text="Ingrese la marca del vehículo")
    model = models.CharField(max_length=100, help_text="Ingrese el modelo del vehículo")
    plate = models.CharField(max_length=10, unique=True, help_text="Ingrese la placa del vehículo")
    status = models.CharField(
        max_length=12,
        choices=STATUS_CHOICES,
        default='AVAILABLE',
        help_text="Estado actual del vehículo"
    )
    customer = models.ForeignKey(Customers,on_delete=models.CASCADE,related_name='vehicles',help_text="Seleccione el cliente propietario del vehículo")

    def __str__(self):
        return f"{self.brand} {self.model} - {self.plate}"

    class Meta:
        verbose_name = "vehicle"
        verbose_name_plural = "vehicles"
        