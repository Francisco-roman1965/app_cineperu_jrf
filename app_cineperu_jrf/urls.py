"""
URL configuration for app_cineperu_jrf project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
"""
URL configuration for app_cineperu_jrf project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),

    # Incluir todas las URLs de las apps
    # El orden es importante: primero las rutas más específicas
    path('', include('pelicula.urls')),  # Home y rutas de películas
    path('', include('funcion.urls')),  # Rutas de funciones
    path('', include('entrada.urls')),  # Rutas de entradas
    path('', include('snack.urls')),  # Rutas de snacks
]

