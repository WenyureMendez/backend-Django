from django.contrib import admin
from apps.customers_vehicles.models import Customers, Vehicles
# Register your models here.
class CustomersAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'phone', 'status')
    search_fields = ('first_name', 'last_name', 'email', 'phone')
    list_filter = ('status',)
    ordering = ('first_name',)

class VehiclesAdmin(admin.ModelAdmin):
    list_display = ('id', 'plate', 'brand', 'model', 'status', 'customer')
    search_fields = ('plate', 'brand', 'model', 'customer__first_name', 'customer__last_name')
    list_filter = ('brand', 'status')
    ordering = ('brand',)

admin.site.register(Customers, CustomersAdmin)
admin.site.register(Vehicles, VehiclesAdmin)
