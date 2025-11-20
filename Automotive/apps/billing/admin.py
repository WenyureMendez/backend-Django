from django.contrib import admin
from apps.billing.models import Invoices, Payments

# Register your models here.

class PaymentsInline(admin.TabularInline):
    model = Payments
    extra = 1


class InvoicesAdmin(admin.ModelAdmin):
    list_display = ('id', 'workorder', 'date', 'total')
    search_fields = ('id', 'workorder__id')
    list_filter = ('date',)
    date_hierarchy = 'date'
    inlines = (PaymentsInline,)
    ordering = ('-date',)


class PaymentsAdmin(admin.ModelAdmin):
    list_display = ('invoices', 'amount', 'payment_date', 'method')
    search_fields = ('invoices__id', 'method')
    list_filter = ('payment_date', 'method')
    ordering = ('-payment_date',)


admin.site.register(Invoices, InvoicesAdmin)
admin.site.register(Payments, PaymentsAdmin)