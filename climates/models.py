# Autor: Keyla Guedez - 15091470
# Actividad sumativa III - Programación V
# Fecha: 10/03/26

from django.db import models

class CityClimate(models.Model):  
    """
    Modelo para almacenar información climática de ciudades
    """
    # CATEGORÍAS DE CLIMA
    CLIMATE_TYPES = [
        ('tropical', 'Tropical'),
        ('dry', 'Seco'),
        ('temperate', 'Templado'),
        ('continental', 'Continental'),
        ('polar', 'Polar'),
    ]
    
    city = models.CharField(
        max_length=100,
        verbose_name="Ciudad",
        help_text="Nombre de la ciudad"
    )
    country = models.CharField( 
        max_length=100,
        verbose_name="País",
        help_text="País donde se encuentra la ciudad"
    )
    temperature = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Temperatura (°C)",
        help_text="Temperatura en grados Celsius"
    )
    humidity = models.IntegerField(  
        verbose_name="Humedad (%)",
        help_text="Porcentaje de humedad",
        default=0
    )
    climate_type = models.CharField(  
        max_length=20,
        choices=CLIMATE_TYPES,
        verbose_name="Tipo de clima",
        default='temperate'
    )
    description = models.TextField(  
        max_length=500,
        verbose_name="Descripción",
        help_text="Descripción del clima actual",
        blank=True
    )
    last_updated = models.DateTimeField(
        auto_now=True,
        verbose_name="Última actualización"
    )
    
    class Meta:
        verbose_name = "Clima de Ciudad"
        verbose_name_plural = "Climas de Ciudades"
        ordering = ['country', 'city']
        unique_together = ['city', 'country']  # Combinación ciudad-país
    
    def __str__(self):
        return f"{self.city}, {self.country}: {self.temperature}°C"
    
    def celsius_to_fahrenheit(self): 
        """Convierte temperatura a Fahrenheit"""
        return (self.temperature * 9/5) + 32