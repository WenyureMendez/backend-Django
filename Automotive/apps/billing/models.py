from django.db import models
from apps.workorders.models import Workorders  


class Invoices(models.Model):
    date = models.DateField(
        help_text="Ingrese la fecha de la factura"
    )
    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Ingrese el total del servicio"
    )
    workorder = models.ForeignKey(
        Workorders,
        on_delete=models.CASCADE,
        related_name='invoices',
        help_text="Seleccione la orden de trabajo asociada"
    )

    def __str__(self):
        # Mostramos algo descriptivo y legible en el admin
        return f"invoices #{self.id} - {self.date} - Total: ${self.total}"

    class Meta:
        verbose_name = "invoices"
        verbose_name_plural = "invoices"


class Payments(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('CASH', 'Efectivo'),
        ('CARD', 'Tarjeta'),
        ('TRANSFER', 'Transferencia'),
        ('OTHER', 'Otro'),
    ]

    invoices = models.ForeignKey(
        Invoices,
        on_delete=models.CASCADE,
        related_name='payments',
        help_text="Seleccione la factura asociada"
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Ingrese la cantidad del pago"
    )
    payment_date = models.DateField(
        help_text="Ingrese la fecha del pago"
    )
    method = models.CharField(
        max_length=10,
        choices=PAYMENT_METHOD_CHOICES,
        default='CASH',
        help_text="Seleccione el método de pago"
    )

    def __str__(self):
        # Convertimos todo a string y mostramos algo legible
        return f"payments ${self.amount} - {self.get_method_display()} - {self.payment_date}"

    class Meta:
        verbose_name = "Payment"
        verbose_name_plural = "Payments"
