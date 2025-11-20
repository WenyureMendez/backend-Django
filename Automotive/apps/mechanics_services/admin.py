from django.contrib import admin
from apps.mechanics_services.models import Mechanics, Services
# Register your models here.
class MechanicsAdmin(admin.ModelAdmin):
    list_display  = ('id', 'first_name', 'last_name', 'specialty', 'status')
    search_fields = ('first_name', 'last_name', 'specialty')
    list_filter   = ('status',)
    ordering      = ('first_name',)


class ServicesAdmin(admin.ModelAdmin):
    list_display  = ('id', 'name', 'price')
    search_fields = ('name',)
    ordering      = ('name',)


admin.site.register(Mechanics, MechanicsAdmin)
admin.site.register(Services, ServicesAdmin)