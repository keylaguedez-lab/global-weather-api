from django.contrib import admin

# Autor: Keyla Guedez - 15091470
# Actividad sumativa III - Programación V
# Fecha: 10/03/26

from .models import CityClimate

@admin.register(CityClimate)
class CityClimateAdmin(admin.ModelAdmin):
    list_display = ('city', 'country', 'temperature', 'humidity', 'climate_type', 'last_updated')
    list_filter = ('country', 'climate_type', 'last_updated')
    search_fields = ('city', 'country', 'description')
    ordering = ('country', 'city')
    
    fieldsets = (
        ('Ubicación', {
            'fields': ('city', 'country')
        }),
        ('Datos Climáticos', {
            'fields': ('temperature', 'humidity', 'climate_type', 'description')
        }),
        ('Información Temporal', {
            'fields': ('last_updated',),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('last_updated',)