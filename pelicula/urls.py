from django.urls import path
from . import views

# Namespace para la app pelicula
app_name = 'pelicula'

urlpatterns = [
    # Ruta principal - Home del cine
    path('', views.home_view, name='home'),

    # Listado de todas las películas
    path('peliculas/', views.peliculas_list_view, name='peliculas_list'),

    # Detalle de una película específica
    path('peliculas/<int:id>/', views.pelicula_detail_view, name='pelicula_detail'),

    # Cartelera (solo películas activas)
    path('cartelera/', views.cartelera_view, name='cartelera'),
]
