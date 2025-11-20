from django.db import models

# Create your models here.
class Spareparts(models.Model):
    name = models.CharField(max_length=100,help_text="Ingrese el nombre del repuesto")
    price = models.DecimalField(max_digits=10,decimal_places=2,help_text="Ingrese el precio del repuesto")
    stock = models.PositiveIntegerField(help_text="Ingrese la cantidad disponible en inventario")
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "sparepart"
        verbose_name_plural = "spareparts"
