# Autor: Keyla Guedez - 15091470
# Actividad sumativa III - Programación V
# Fecha: 10/03/26

from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import CityClimate
from decimal import Decimal

class CityClimateModelTest(TestCase):
    """Pruebas del modelo CityClimate"""
    
    def setUp(self):
        """Configuración inicial para las pruebas del modelo"""
        self.climate = CityClimate.objects.create(
            city="Caracas",
            country="Venezuela",
            temperature=26.5,
            humidity=75,
            climate_type="tropical",
            description="Clima cálido con lluvias ocasionales"
        )
    
    def test_model_creation(self):
        """Prueba: Verificar que el modelo se crea correctamente"""
        self.assertEqual(self.climate.city, "Caracas")
        self.assertEqual(self.climate.country, "Venezuela")
        self.assertEqual(self.climate.temperature, Decimal('26.5'))
        self.assertEqual(self.climate.humidity, 75)
        self.assertEqual(self.climate.climate_type, "tropical")
        self.assertEqual(self.climate.description, "Clima cálido con lluvias ocasionales")
    
    def test_celsius_to_fahrenheit(self):
        """Prueba: Conversión de Celsius a Fahrenheit"""
        fahrenheit = self.climate.celsius_to_fahrenheit()
        # Convertimos a float para comparar
        self.assertEqual(float(fahrenheit), 79.7)
    
    def test_string_representation(self):
        """Prueba: Representación en string del modelo"""
        self.assertEqual(
            str(self.climate),
            "Caracas, Venezuela: 26.5°C"
        )
    
    def test_unique_together_constraint(self):
        """Prueba: No permitir ciudad y país duplicados"""
        with self.assertRaises(Exception):
            CityClimate.objects.create(
                city="Caracas",
                country="Venezuela",
                temperature=30.0,
                humidity=80,
                climate_type="tropical"
            )


class CityClimateAPITest(TestCase):
    """Pruebas de la API de CityClimate"""
    
    def setUp(self):
        """Configuración inicial para las pruebas de la API"""
        self.client = APIClient()
        
        # Crear usuario de prueba
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )
        
        # Crear datos de prueba
        self.climate1 = CityClimate.objects.create(
            city="Caracas",
            country="Venezuela",
            temperature=26.5,
            humidity=75,
            climate_type="tropical"
        )
        
        self.climate2 = CityClimate.objects.create(
            city="Bogotá",
            country="Colombia",
            temperature=14.5,
            humidity=80,
            climate_type="temperate"
        )
        
        self.valid_data = {
            "city": "Quito",
            "country": "Ecuador",
            "temperature": 15.5,
            "humidity": 70,
            "climate_type": "temperate",
            "description": "Clima de montaña"
        }
    
    def get_response_data(self, response):
        """
        Método auxiliar para manejar respuestas con o sin paginación
        """
        # Si response.data es un diccionario y tiene 'results' (paginación)
        if isinstance(response.data, dict) and 'results' in response.data:
            return response.data['results']
        # Si response.data es una lista (sin paginación)
        elif isinstance(response.data, list):
            return response.data
        # Si es otra cosa, devolver como está
        else:
            return response.data
    
    # ===== PRUEBAS DE ENDPOINTS PÚBLICOS =====
    
    def test_list_climates_public(self):
        """GET público - Listar todos los climas"""
        response = self.client.get('/api/climates/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 2)
    
    def test_retrieve_climate_public(self):
        """GET público - Ver detalle de una ciudad específica"""
        response = self.client.get(f'/api/climates/{self.climate1.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['city'], 'Caracas')
        self.assertEqual(response.data['country'], 'Venezuela')
    
    def test_statistics_endpoint_public(self):
        """GET público - Estadísticas globales"""
        response = self.client.get('/api/climates/statistics/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['total_cities'], 2)
        self.assertEqual(response.data['total_countries'], 2)
    
    def test_statistics_endpoint_empty(self):
        """Estadísticas cuando no hay datos"""
        CityClimate.objects.all().delete()
        response = self.client.get('/api/climates/statistics/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['message'], 'No hay datos disponibles')
        self.assertEqual(response.data['total_cities'], 0)
    
    def test_by_country_endpoint(self):
        """GET público - Filtrar por país"""
        response = self.client.get('/api/climates/by_country/?country=Venezuela')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['country'], 'Venezuela')
        self.assertEqual(response.data['total_cities'], 1)
    
    def test_by_country_endpoint_no_country(self):
        """Endpoint por país sin especificar país"""
        response = self.client.get('/api/climates/by_country/')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
    
    # ===== PRUEBAS DE FILTROS =====
    
    def test_filter_by_country(self):
        """Filtrar por país exacto"""
        response = self.client.get('/api/climates/?country=Venezuela')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['city'], "Caracas")
    
    def test_filter_by_climate_type(self):
        """Filtrar por tipo de clima"""
        response = self.client.get('/api/climates/?climate_type=tropical')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['city'], "Caracas")
    
    def test_filter_temperature_greater_than(self):
        """Filtrar temperatura mayor o igual a (gte)"""
        response = self.client.get('/api/climates/?temperature__gte=20')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['city'], "Caracas")
    
    def test_filter_temperature_less_than(self):
        """Filtrar temperatura menor o igual a (lte)"""
        response = self.client.get('/api/climates/?temperature__lte=20')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['city'], "Bogotá")
    
    def test_filter_temperature_range(self):
        """Filtrar por rango de temperatura"""
        response = self.client.get('/api/climates/?temperature__gte=10&temperature__lte=20')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['city'], "Bogotá")
    
    def test_filter_humidity_greater_than(self):
        """Filtrar humedad mayor o igual a"""
        response = self.client.get('/api/climates/?humidity__gte=78')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['city'], "Bogotá")
    
    def test_search_functionality(self):
        """Búsqueda textual en ciudad, país y descripción"""
        # Buscar por ciudad
        response = self.client.get('/api/climates/?search=Caracas')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['city'], "Caracas")
    
    def test_ordering_ascending(self):
        """Ordenamiento ascendente por ciudad"""
        response = self.client.get('/api/climates/?ordering=city')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(data[0]['city'], "Bogotá")
        self.assertEqual(data[1]['city'], "Caracas")
    
    def test_ordering_descending(self):
        """Ordenamiento descendente por temperatura"""
        response = self.client.get('/api/climates/?ordering=-temperature')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = self.get_response_data(response)
        self.assertEqual(data[0]['city'], "Caracas")
        self.assertEqual(data[1]['city'], "Bogotá")
    
    # ===== PRUEBAS DE AUTENTICACIÓN =====
    
    def test_create_climate_unauthenticated(self):
        """POST sin autenticación debe fallar (401 o 403)"""
        response = self.client.post('/api/climates/', self.valid_data, format='json')
        # Aceptamos tanto 401 como 403
        self.assertIn(response.status_code, [401, 403])
    
    def test_create_climate_authenticated(self):
        """POST con autenticación debe funcionar"""
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/climates/', self.valid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_update_climate_authenticated_put(self):
        """PUT con autenticación (todos los campos)"""
        self.client.force_authenticate(user=self.user)
        
        update_data = {
            "city": "Caracas",
            "country": "Venezuela",
            "temperature": 28.0,
            "humidity": 78,
            "climate_type": "tropical",
            "description": "Actualizado con PUT"
        }
        response = self.client.put(f'/api/climates/{self.climate1.id}/', update_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_partial_update_climate_authenticated_patch(self):
        """PATCH con autenticación (solo temperatura)"""
        self.client.force_authenticate(user=self.user)
        response = self.client.patch(
            f'/api/climates/{self.climate1.id}/',
            {'temperature': 27.5},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    # ===== PRUEBAS DE ENDPOINTS PERSONALIZADOS =====
    
    def test_update_temperature_custom_endpoint(self):
        """Endpoint personalizado para actualizar solo temperatura"""
        self.client.force_authenticate(user=self.user)
        
        response = self.client.post(
            f'/api/climates/{self.climate1.id}/update_temperature/',
            {'temperature': 29.0},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_update_temperature_without_temperature(self):
        """Endpoint update_temperature sin enviar temperatura"""
        self.client.force_authenticate(user=self.user)
        
        response = self.client.post(
            f'/api/climates/{self.climate1.id}/update_temperature/',
            {},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
    
    # ===== PRUEBAS DE VALIDACIÓN =====
    
    def test_create_climate_invalid_temperature(self):
        """Validación de temperatura fuera de rango"""
        self.client.force_authenticate(user=self.user)
        
        invalid_data = self.valid_data.copy()
        invalid_data['temperature'] = 100
        
        response = self.client.post('/api/climates/', invalid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('temperature', response.data)
    
    def test_create_climate_invalid_humidity(self):
        """Validación de humedad fuera de rango"""
        self.client.force_authenticate(user=self.user)
        
        invalid_data = self.valid_data.copy()
        invalid_data['humidity'] = 150
        
        response = self.client.post('/api/climates/', invalid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('humidity', response.data)
    
    def test_create_climate_missing_required_fields(self):
        """Validación de campos requeridos faltantes"""
        self.client.force_authenticate(user=self.user)
        
        incomplete_data = {
            "temperature": 25.0,
            "humidity": 70,
            "climate_type": "tropical"
        }
        
        response = self.client.post('/api/climates/', incomplete_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('city', response.data)
        self.assertIn('country', response.data)


class CityClimatePermissionsTest(TestCase):
    """Pruebas específicas de permisos"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.climate = CityClimate.objects.create(
            city="Caracas",
            country="Venezuela",
            temperature=26.5,
            humidity=75,
            climate_type="tropical"
        )
        self.valid_data = {
            "city": "Quito",
            "country": "Ecuador",
            "temperature": 15.5,
            "humidity": 70,
            "climate_type": "temperate"
        }
    
    def test_get_public(self):
        """GET debe ser público"""
        response = self.client.get('/api/climates/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_post_private(self):
        """POST debe requerir autenticación (401 o 403)"""
        response = self.client.post('/api/climates/', self.valid_data, format='json')
        self.assertIn(response.status_code, [401, 403])
    
    def test_put_private(self):
        """PUT debe requerir autenticación (401 o 403)"""
        response = self.client.put(f'/api/climates/{self.climate.id}/', self.valid_data, format='json')
        self.assertIn(response.status_code, [401, 403])
    
    def test_delete_private(self):
        """DELETE debe requerir autenticación (401 o 403)"""
        response = self.client.delete(f'/api/climates/{self.climate.id}/')
        self.assertIn(response.status_code, [401, 403])
    
    def test_post_authenticated(self):
        """POST autenticado debe funcionar"""
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/climates/', self.valid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


class CityClimateJWTTest(TestCase):
    """Pruebas específicas para autenticación JWT"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='jwtuser',
            password='jwtpass123'
        )
    
    def test_obtain_token(self):
        """Obtener token JWT con credenciales válidas"""
        response = self.client.post('/api/auth/token/', {
            'username': 'jwtuser',
            'password': 'jwtpass123'
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
    
    def test_obtain_token_invalid_credentials(self):
        """Obtener token con credenciales inválidas"""
        response = self.client.post('/api/auth/token/', {
            'username': 'jwtuser',
            'password': 'wrongpassword'
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_refresh_token(self):
        """Refrescar token JWT"""
        # Primero obtener token
        token_response = self.client.post('/api/auth/token/', {
            'username': 'jwtuser',
            'password': 'jwtpass123'
        }, format='json')
        
        refresh_token = token_response.data['refresh']
        
        # Refrescar token
        response = self.client.post('/api/auth/token/refresh/', {
            'refresh': refresh_token
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
    
    def test_verify_token(self):
        """Verificar token JWT"""
        # Primero obtener token
        token_response = self.client.post('/api/auth/token/', {
            'username': 'jwtuser',
            'password': 'jwtpass123'
        }, format='json')
        
        access_token = token_response.data['access']
        
        # Verificar token
        response = self.client.post('/api/auth/token/verify/', {
            'token': access_token
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {})