from django.urls import path
from . import views

# Namespace para la app funcion
app_name = 'funcion'

urlpatterns = [
    # Listado de funciones para una película específica
    # El parámetro id_pelicula se pasa en la URL
    path('peliculas/<int:id_pelicula>/funciones/',
         views.funciones_list_view,
         name='funciones_list'),
]
