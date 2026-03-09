from django.shortcuts import render

# Autor: Keyla Guedez - 15091470
# Actividad sumativa III - Programación V
# Fecha: 10/03/26

from django.db import models  
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly 
from django_filters.rest_framework import DjangoFilterBackend
from .models import CityClimate
from .serializers import CityClimateSerializer

class CityClimateViewSet(viewsets.ModelViewSet):
    """
    ViewSet avanzado con filtros y acciones personalizadas
    """
    queryset = CityClimate.objects.all()
    serializer_class = CityClimateSerializer
    permission_classes = [IsAuthenticatedOrReadOnly] 
    
    # Filtros avanzados
    filter_backends = [
        DjangoFilterBackend, 
        filters.SearchFilter, 
        filters.OrderingFilter
    ]
    
    # Campos por los que se puede filtrar exactamente
    filterset_fields = {
        'country': ['exact'],
        'climate_type': ['exact'],
        'temperature': ['gte', 'lte', 'exact'],
        'humidity': ['gte', 'lte'],
    }
    
    # Campos de búsqueda (búsqueda parcial)
    search_fields = ['city', 'country', 'description']
    
    # Campos de ordenamiento
    ordering_fields = ['city', 'country', 'temperature', 'last_updated']
    ordering = ['country', 'city']  # Orden por defecto
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """
        Endpoint personalizado: Estadísticas globales
        GET /api/climates/statistics/
        """
        total_cities = self.queryset.count()
        if total_cities == 0:
            return Response({
                'message': 'No hay datos disponibles',
                'total_cities': 0
            })
        
        stats = {
            'total_cities': total_cities,
            'total_countries': self.queryset.values('country').distinct().count(),
            'average_temperature': self.queryset.aggregate(models.Avg('temperature'))['temperature__avg'],
            'max_temperature': self.queryset.aggregate(models.Max('temperature'))['temperature__max'],
            'min_temperature': self.queryset.aggregate(models.Min('temperature'))['temperature__min'],
            'average_humidity': self.queryset.aggregate(models.Avg('humidity'))['humidity__avg'],
        }
        return Response(stats)
    
    @action(detail=False, methods=['get'])
    def by_country(self, request):
        """
        Endpoint personalizado: Agrupar por país
        GET /api/climates/by_country/?country=Venezuela
        """
        country = request.query_params.get('country', None)
        if country:
            cities = self.queryset.filter(country__iexact=country)
            serializer = self.get_serializer(cities, many=True)
            return Response({
                'country': country,
                'total_cities': cities.count(),
                'cities': serializer.data
            })
        return Response(
            {'error': 'Debe especificar un país'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=True, methods=['post'])
    def update_temperature(self, request, pk=None):
        """
        Endpoint personalizado: Actualizar solo temperatura
        POST /api/climates/1/update_temperature/
        """
        climate = self.get_object()
        new_temp = request.data.get('temperature')
        
        if new_temp is None:
            return Response(
                {'error': 'Debe proporcionar temperature'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            climate.temperature = float(new_temp)
            climate.save()
            serializer = self.get_serializer(climate)
            return Response(serializer.data)
        except ValueError:
            return Response(
                {'error': 'Temperatura inválida'},
                status=status.HTTP_400_BAD_REQUEST
            )
