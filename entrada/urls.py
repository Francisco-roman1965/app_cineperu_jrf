from django.urls import path
from . import views

app_name = 'entrada'

urlpatterns = [
    # URL para ver entradas de una función específica
    path('funciones/<int:id_funcion>/entradas/',
         views.entradas_list_view,
         name='entradas_list'),
]