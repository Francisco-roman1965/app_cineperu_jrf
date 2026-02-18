from django.urls import path
from . import views

# Namespace para la app snack
app_name = 'snack'

urlpatterns = [
    # Listado de snacks comprados para una entrada específica
    # El parámetro id_entrada se pasa en la URL
    path('entradas/<int:id_entrada>/snacks/',
         views.snacks_list_view,
         name='snacks_list'),
]
