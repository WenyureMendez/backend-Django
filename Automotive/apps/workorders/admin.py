from django.contrib import admin
from apps.workorders.models import Workorders, WorkorderService, WorkorderSparepart
# Register your models here.

class WorkorderServicesInline(admin.TabularInline):
    model = WorkorderService
    extra = 1

class WorkorderSparepartsInline(admin.TabularInline):
    model = WorkorderSparepart
    extra = 1

class WorkordersAdmin(admin.ModelAdmin):
    list_display  = ('id', 'vehicle', 'mechanic', 'start_date', 'end_date', 'status')
    search_fields = ('vehicle__plate', 'mechanic__first_name', 'mechanic__last_name')
    list_filter   = ('status', 'start_date')
    date_hierarchy = 'start_date'
    inlines = (WorkorderServicesInline, WorkorderSparepartsInline)

admin.site.register(Workorders, WorkordersAdmin)
admin.site.register(WorkorderService)
admin.site.register(WorkorderSparepart)
