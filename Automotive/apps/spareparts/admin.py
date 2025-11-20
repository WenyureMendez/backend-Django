from django.contrib import admin
from apps.spareparts.models import Spareparts
# Register your models here.

class SparepartsAdmin(admin.ModelAdmin):
    list_display  = ('id', 'name', 'price', 'stock')
    search_fields = ('name',)
    ordering      = ('name',)

admin.site.register(Spareparts, SparepartsAdmin)
