# Global Weather API

API RESTful avanzada para consultar información climática de ciudades del mundo.

## Características

- ✅ CRUD completo de información climática
- ✅ Autenticación JWT (JSON Web Tokens)
- ✅ Filtros avanzados por país, temperatura, humedad
- ✅ Búsqueda textual en ciudades y países
- ✅ Ordenamiento por múltiples campos
- ✅ Paginación automática
- ✅ Endpoints personalizados (estadísticas, agrupación)
- ✅ Validaciones robustas
- ✅ Pruebas unitarias completas

## Tecnologías

- Python 3.x
- Django 4.x
- Django REST Framework
- JWT Authentication
- SQLite (desarrollo)

## Requisitos

- Python 3.8 o superior
- pip
- Git (opcional)

## Instalación

```bash
# 1. Clonar repositorio
git clone https://github.com/keylaguedez-lab/global-weather-api.git
cd global-weather-api
```

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Ejecutar migraciones
python manage.py migrate

# 6. Cargar datos de ejemplo (opcional)
python manage.py loaddata initial_data.json

# 7. Crear superusuario
python manage.py createsuperuser

# 8. Iniciar servidor
python manage.py runserver

## Estructura del proyecto

global_weather_project/
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
├── db.sqlite3
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── climates/
    ├── __init__.py
    ├── admin.py
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── tests.py
    └── fixtures/
        └── initial_data.json
		
### URLs 

## PÚBLICAS:
├── GET  http://127.0.0.1:8000/api/climates/
├── GET  http://127.0.0.1:8000/api/climates/1/
├── GET  http://127.0.0.1:8000/api/climates/statistics/
├── GET  http://127.0.0.1:8000/api/climates/by_country/?country=Venezuela

## AUTENTICACIÓN:
├── POST http://127.0.0.1:8000/api/auth/token/
├── POST http://127.0.0.1:8000/api/auth/token/refresh/
├── POST http://127.0.0.1:8000/api/auth/token/verify/

## PRIVADAS (requieren token Bearer):
├── POST   http://127.0.0.1:8000/api/climates/
├── PUT    http://127.0.0.1:8000/api/climates/1/
├── PATCH  http://127.0.0.1:8000/api/climates/1/
├── DELETE http://127.0.0.1:8000/api/climates/1/
├── POST   http://127.0.0.1:8000/api/climates/1/update_temperature/

## ADMIN:
├── http://127.0.0.1:8000/admin/		
		
### Autor

Keyla Guédez - Desarrollo del proyecto de temperatura	