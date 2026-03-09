# Autor: Keyla Guedez - 15091470
# Actividad sumativa III - Programación V
# Fecha: 10/03/26

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def home(request):
    """Página de bienvenida"""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Global Weather API</title>
        <style>
            body { font-family: Arial; margin: 40px; background: #f0f8ff; }
            h1 { color: #2c3e50; border-bottom: 3px solid #3498db; }
            .endpoint { background: white; margin: 10px 0; padding: 15px; border-radius: 5px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
            .method { display: inline-block; padding: 3px 8px; border-radius: 3px; color: white; font-weight: bold; }
            .get { background: #3498db; }
            .post { background: #2ecc71; }
            .put { background: #f39c12; }
            .delete { background: #e74c3c; }
            code { background: #ecf0f1; padding: 2px 5px; border-radius: 3px; }
        </style>
    </head>
    <body>
        <h1>🌍 Global Weather API</h1>
        <p>API RESTful para consultar información climática de ciudades del mundo</p>
        
        <h2>📋 Endpoints Disponibles</h2>
        
        <div class="endpoint">
            <span class="method get">GET</span> <code>/api/climates/</code>
            <p>Lista todos los climas (público)</p>
        </div>
        
        <div class="endpoint">
            <span class="method get">GET</span> <code>/api/climates/&lt;id&gt;/</code>
            <p>Detalle de una ciudad (público)</p>
        </div>
        
        <div class="endpoint">
            <span class="method post">POST</span> <code>/api/climates/</code>
            <p>Crear nuevo registro (requiere autenticación)</p>
        </div>
        
        <div class="endpoint">
            <span class="method get">GET</span> <code>/api/climates/statistics/</code>
            <p>Estadísticas globales (público)</p>
        </div>
        
        <div class="endpoint">
            <span class="method get">GET</span> <code>/api/climates/by_country/?country=</code>
            <p>Filtrar por país (público)</p>
        </div>
        
        <h2>🔑 Autenticación JWT</h2>
        
        <div class="endpoint">
            <span class="method post">POST</span> <code>/api/auth/token/</code>
            <p>Obtener token de acceso (enviar username/password)</p>
        </div>
        
        <div class="endpoint">
            <span class="method post">POST</span> <code>/api/auth/token/refresh/</code>
            <p>Refrescar token expirado</p>
        </div>
        
        <h2>🔧 Filtros Disponibles</h2>
        <ul>
            <li><code>?country=Venezuela</code> - Filtrar por país exacto</li>
            <li><code>?climate_type=tropical</code> - Filtrar por tipo de clima</li>
            <li><code>?temperature__gte=25</code> - Temperatura mayor o igual a 25°C</li>
            <li><code>?temperature__lte=15</code> - Temperatura menor o igual a 15°C</li>
            <li><code>?search=Caracas</code> - Búsqueda en ciudad, país o descripción</li>
            <li><code>?ordering=-temperature</code> - Ordenar por temperatura descendente</li>
        </ul>
        
        <h2>🇻🇪 Ejemplo de datos</h2>
        <pre>
{
    "city": "Caracas",
    "country": "Venezuela",
    "temperature": 26.5,
    "humidity": 75,
    "climate_type": "tropical",
    "description": "Clima cálido con lluvias ocasionales"
}
        </pre>
        
        <p><a href="/admin/">🔐 Panel de Administración</a></p>
    </body>
    </html>
    """
    from django.http import HttpResponse
    return HttpResponse(html)

urlpatterns = [
    path('', home),  # Página principal personalizada
    path('admin/', admin.site.urls),
    path('api/', include('climates.urls')),
]