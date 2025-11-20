from django.db import models

# Create your models here.
class Mechanics(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]

    first_name = models.CharField(max_length=100, help_text="Ingrese el nombre del mecánico")
    last_name = models.CharField(max_length=100, help_text="Ingrese el apellido del mecánico")
    specialty = models.CharField(max_length=100, help_text="Ingrese la especialidad del mecánico")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado del mecánico"
    )

    def __str__(self):
        return self.first_name

    class Meta:
        verbose_name = "mechanic"
        verbose_name_plural = "mechanics"


class Services(models.Model):
    name = models.CharField(max_length=100, help_text="Ingrese el nombre del servicio")
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Ingrese el precio del servicio")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "service"
        verbose_name_plural = "services"