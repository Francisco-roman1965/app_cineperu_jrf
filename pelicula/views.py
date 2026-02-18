from django.shortcuts import render, get_object_or_404
from django.http import Http404

# ============================================
# DATOS HARDCODEADOS (15+ registros)
# ============================================

# Lista de 15 películas (hardcodeadas)
PELICULAS_HARDCODE = [
    {
        'id': 1,
        'titulo': 'Dune: Parte Dos',
        'duracion_min': 166,
        'genero': 'Ciencia Ficción',
        'clasificacion': '14+',
        'activa': True,
        'director': 'Denis Villeneuve',
        'fecha_estreno': '2024-02-29'
    },
    {
        'id': 2,
        'titulo': 'Kung Fu Panda 4',
        'duracion_min': 94,
        'genero': 'Animación',
        'clasificacion': 'APT',
        'activa': True,
        'director': 'Mike Mitchell',
        'fecha_estreno': '2024-03-07'
    },
    {
        'id': 3,
        'titulo': 'Poor Things',
        'duracion_min': 141,
        'genero': 'Comedia',
        'clasificacion': '18+',
        'activa': True,
        'director': 'Yorgos Lanthimos',
        'fecha_estreno': '2024-01-25'
    },
    {
        'id': 4,
        'titulo': 'The Chosen: Temporada 4',
        'duracion_min': 120,
        'genero': 'Drama',
        'clasificacion': '12+',
        'activa': False,
        'director': 'Dallas Jenkins',
        'fecha_estreno': '2024-02-01'
    },
    {
        'id': 5,
        'titulo': 'Bob Marley: One Love',
        'duracion_min': 107,
        'genero': 'Biografía',
        'clasificacion': '12+',
        'activa': True,
        'director': 'Reinaldo Marcus Green',
        'fecha_estreno': '2024-02-15'
    },
    {
        'id': 6,
        'titulo': 'Madame Web',
        'duracion_min': 116,
        'genero': 'Superhéroes',
        'clasificacion': '12+',
        'activa': False,
        'director': 'SJ Clarkson',
        'fecha_estreno': '2024-02-14'
    },
    {
        'id': 7,
        'titulo': 'Intensamente 2',
        'duracion_min': 100,
        'genero': 'Animación',
        'clasificacion': 'APT',
        'activa': True,
        'director': 'Kelsey Mann',
        'fecha_estreno': '2024-06-13'
    },
    {
        'id': 8,
        'titulo': 'Godzilla y Kong: El Nuevo Imperio',
        'duracion_min': 115,
        'genero': 'Acción',
        'clasificacion': '12+',
        'activa': True,
        'director': 'Adam Wingard',
        'fecha_estreno': '2024-03-28'
    },
    {
        'id': 9,
        'titulo': 'Ferrari',
        'duracion_min': 130,
        'genero': 'Drama',
        'clasificacion': '14+',
        'activa': False,
        'director': 'Michael Mann',
        'fecha_estreno': '2024-01-04'
    },
    {
        'id': 10,
        'titulo': 'Cazafantasmas: Imperio Helado',
        'duracion_min': 125,
        'genero': 'Comedia',
        'clasificacion': '12+',
        'activa': True,
        'director': 'Gil Kenan',
        'fecha_estreno': '2024-03-21'
    },
    {
        'id': 11,
        'titulo': 'Oppenheimer',
        'duracion_min': 180,
        'genero': 'Drama',
        'clasificacion': '14+',
        'activa': False,
        'director': 'Christopher Nolan',
        'fecha_estreno': '2023-07-20'
    },
    {
        'id': 12,
        'titulo': 'Wonka',
        'duracion_min': 116,
        'genero': 'Musical',
        'clasificacion': 'APT',
        'activa': False,
        'director': 'Paul King',
        'fecha_estreno': '2023-12-07'
    },
    {
        'id': 13,
        'titulo': 'La Zona de Interés',
        'duracion_min': 105,
        'genero': 'Drama',
        'clasificacion': '12+',
        'activa': True,
        'director': 'Jonathan Glazer',
        'fecha_estreno': '2024-02-22'
    },
    {
        'id': 14,
        'titulo': 'Priscilla',
        'duracion_min': 113,
        'genero': 'Biografía',
        'clasificacion': '14+',
        'activa': False,
        'director': 'Sofia Coppola',
        'fecha_estreno': '2024-01-11'
    },
    {
        'id': 15,
        'titulo': 'Saltburn',
        'duracion_min': 131,
        'genero': 'Drama',
        'clasificacion': '18+',
        'activa': True,
        'director': 'Emerald Fennell',
        'fecha_estreno': '2024-01-18'
    }
]


# ============================================
# VISTAS
# ============================================

def home_view(request):
    """
    Vista para la página principal (URL: /)
    Template: cine/templates/cine/home.html
    """
    context = {
        'nombre_cine': 'Cine Perú JRF',
        'pelicula_destacada': 'Dune: Parte Dos',
        'total_funciones': 24,
        'mensaje_bienvenida': '¡Bienvenidos al mejor cine del Perú!',
        'horario_atencion': '10:00 AM - 11:00 PM',
        'telefono': '(01) 123-4567'
    }
    return render(request, 'cine/home.html', context)


def peliculas_list_view(request):
    """
    Vista para listar todas las películas (URL: /peliculas/)
    Template: cine/templates/cine/peliculas_list.html
    """
    context = {
        'peliculas': PELICULAS_HARDCODE,
        'total_peliculas': len(PELICULAS_HARDCODE)
    }
    return render(request, 'cine/peliculas_list.html', context)


def pelicula_detail_view(request, id):
    """
    Vista para mostrar detalle de una película (URL: /peliculas/<id>/)
    Template: cine/templates/cine/pelicula_detail.html
    """
    # Buscar la película por ID en la lista hardcodeada
    pelicula_encontrada = None
    for pelicula in PELICULAS_HARDCODE:
        if pelicula['id'] == id:
            pelicula_encontrada = pelicula
            break

    # Si no se encuentra, lanzar error 404
    if not pelicula_encontrada:
        raise Http404("Película no encontrada")

    context = {
        'pelicula': pelicula_encontrada
    }
    return render(request, 'cine/pelicula_detail.html', context)


def cartelera_view(request):
    """
    Vista para mostrar solo películas activas (URL: /cartelera/)
    Template: cine/templates/cine/cartelera.html
    """
    # Filtrar solo películas activas
    peliculas_activas = [p for p in PELICULAS_HARDCODE if p['activa']]

    context = {
        'peliculas': peliculas_activas,
        'total_activas': len(peliculas_activas)
    }
    return render(request, 'cine/cartelera.html', context)