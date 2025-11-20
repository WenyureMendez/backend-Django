from django.contrib import admin
from apps.appointments_insurances.models import Appointment, Insurance
# Register your models here.S

class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('customer', 'vehicle', 'appointment_date', 'reason', 'mechanic')
    search_fields = ('customer__name', 'vehicle__plate', 'mechanic__name')
    list_filter = ('appointment_date',)
    ordering = ('-appointment_date',)


class InsuranceAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'policy_number', 'start_date', 'end_date', 'vehicle')
    search_fields = ('company_name', 'policy_number', 'vehicle__plate')
    list_filter = ('start_date', 'end_date')
    ordering = ('company_name',)

admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(Insurance, InsuranceAdmin)
