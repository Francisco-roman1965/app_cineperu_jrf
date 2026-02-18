from django.shortcuts import render
from django.http import Http404

# ============================================
# DATOS HARDCODEADOS (Funciones)
# ============================================

FUNCIONES_HARDCODE = [
    # Funciones para película 1 (Dune)
    {'id': 1, 'pelicula_id': 1, 'hora': '2024-03-15 16:30', 'precio': 18.50, 'estado': 'DISPONIBLE', 'sala': 'Sala 1'},
    {'id': 2, 'pelicula_id': 1, 'hora': '2024-03-15 19:45', 'precio': 22.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 1'},
    {'id': 3, 'pelicula_id': 1, 'hora': '2024-03-15 22:15', 'precio': 25.00, 'estado': 'AGOTADA', 'sala': 'Sala 1'},
    {'id': 4, 'pelicula_id': 1, 'hora': '2024-03-16 16:30', 'precio': 18.50, 'estado': 'DISPONIBLE', 'sala': 'Sala 1'},
    {'id': 5, 'pelicula_id': 1, 'hora': '2024-03-16 19:45', 'precio': 22.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 1'},

    # Funciones para película 2 (Kung Fu Panda)
    {'id': 6, 'pelicula_id': 2, 'hora': '2024-03-15 15:00', 'precio': 15.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 2'},
    {'id': 7, 'pelicula_id': 2, 'hora': '2024-03-15 17:30', 'precio': 15.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 2'},
    {'id': 8, 'pelicula_id': 2, 'hora': '2024-03-15 20:00', 'precio': 18.00, 'estado': 'CANCELADA', 'sala': 'Sala 2'},
    {'id': 9, 'pelicula_id': 2, 'hora': '2024-03-16 15:00', 'precio': 15.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 2'},

    # Funciones para película 3 (Poor Things)
    {'id': 10, 'pelicula_id': 3, 'hora': '2024-03-15 18:00', 'precio': 20.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 3'},
    {'id': 11, 'pelicula_id': 3, 'hora': '2024-03-15 21:15', 'precio': 22.00, 'estado': 'AGOTADA', 'sala': 'Sala 3'},
    {'id': 12, 'pelicula_id': 3, 'hora': '2024-03-16 18:00', 'precio': 20.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 3'},

    # Funciones para película 5 (Bob Marley)
    {'id': 13, 'pelicula_id': 5, 'hora': '2024-03-15 19:00', 'precio': 18.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 4'},
    {'id': 14, 'pelicula_id': 5, 'hora': '2024-03-15 21:30', 'precio': 20.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 4'},
    {'id': 15, 'pelicula_id': 5, 'hora': '2024-03-16 19:00', 'precio': 18.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 4'},

    # Funciones para película 7 (Intensamente 2)
    {'id': 16, 'pelicula_id': 7, 'hora': '2024-03-15 14:30', 'precio': 15.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 5'},
    {'id': 17, 'pelicula_id': 7, 'hora': '2024-03-15 17:00', 'precio': 15.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 5'},
    {'id': 18, 'pelicula_id': 7, 'hora': '2024-03-15 19:30', 'precio': 18.00, 'estado': 'DISPONIBLE', 'sala': 'Sala 5'},

    # Funciones para película 8 (Godzilla y Kong)
    {'id': 19, 'pelicula_id': 8, 'hora': '2024-03-15 20:30', 'precio': 22.00, 'estado': 'DISPONIBLE', 'sala': 'VIP'},
    {'id': 20, 'pelicula_id': 8, 'hora': '2024-03-16 20:30', 'precio': 22.00, 'estado': 'DISPONIBLE', 'sala': 'VIP'},
]


# ============================================
# VISTAS
# ============================================

def funciones_list_view(request, id_pelicula):
    """
    Vista para listar funciones de una película (URL: /peliculas/<id_pelicula>/funciones/)
    Template: cine/templates/cine/funciones_list.html
    """
    # Buscar el título de la película
    from pelicula.views import PELICULAS_HARDCODE

    pelicula_titulo = None
    for pelicula in PELICULAS_HARDCODE:
        if pelicula['id'] == id_pelicula:
            pelicula_titulo = pelicula['titulo']
            break

    if not pelicula_titulo:
        raise Http404("Película no encontrada")

    # Filtrar funciones por película
    funciones_filtradas = [f for f in FUNCIONES_HARDCODE if f['pelicula_id'] == id_pelicula]

    context = {
        'pelicula': {
            'id': id_pelicula,
            'titulo': pelicula_titulo
        },
        'funciones': funciones_filtradas,
        'total_funciones': len(funciones_filtradas)
    }

    return render(request, 'cine/funciones_list.html', context)