# Autor: Keyla Guedez - 15091470
# Actividad sumativa III - Programación V
# Fecha: 10/03/26

from rest_framework import serializers
from .models import CityClimate

class CityClimateSerializer(serializers.ModelSerializer):
    # Campos calculados
    temperature_fahrenheit = serializers.SerializerMethodField()
    climate_category = serializers.SerializerMethodField()
    
    class Meta:
        model = CityClimate
        fields = [
            'id', 
            'city', 
            'country', 
            'temperature', 
            'temperature_fahrenheit',  # Campo calculado
            'humidity', 
            'climate_type', 
            'climate_category',  # Campo calculado
            'description', 
            'last_updated'
        ]
        read_only_fields = ['last_updated']
    
    def get_temperature_fahrenheit(self, obj):
        """Calcula temperatura en Fahrenheit"""
        return obj.celsius_to_fahrenheit()
    
    def get_climate_category(self, obj):
        """Devuelve la categoría del clima basada en temperatura"""
        temp = float(obj.temperature)
        if temp >= 30:
            return "Muy caliente"
        elif temp >= 20:
            return "Cálido"
        elif temp >= 10:
            return "Templado"
        elif temp >= 0:
            return "Frío"
        else:
            return "Muy frío"
    
    # Validaciones personalizadas
    def validate_temperature(self, value):
        """Valida que la temperatura sea realista"""
        if value < -50 or value > 60:
            raise serializers.ValidationError(
                "La temperatura debe estar entre -50°C y 60°C"
            )
        return value
    
    def validate_humidity(self, value):
        """Valida que la humedad sea un porcentaje válido"""
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                "La humedad debe estar entre 0% y 100%"
            )
        return value