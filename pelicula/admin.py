from django.contrib import admin
from .models import Pelicula


@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Pelicula
    """
    # Campos a mostrar en la lista de películas
    list_display = (
        'id',
        'titulo',
        'genero',
        'clasificacion',
        'duracion_min',
        'activa',
        'fecha_estreno'
    )

    # Campos por los que se puede filtrar
    list_filter = (
        'activa',
        'genero',
        'clasificacion',
        'fecha_estreno'
    )

    # Campos por los que se puede buscar
    search_fields = (
        'titulo',
        'director',
        'genero'
    )

    # Campos que serán links hacia la página de edición
    list_display_links = ('id', 'titulo')

    # Ordenamiento por defecto
    ordering = ('-fecha_estreno', 'titulo')

    # Paginación
    list_per_page = 25

    # Campos editables directamente en la lista
    list_editable = ('activa',)

    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Información Básica', {
            'fields': (
                'titulo',
                'duracion_min',
                'genero',
                'clasificacion'
            )
        }),
        ('Estado y Fechas', {
            'fields': (
                'activa',
                'fecha_estreno',
                'director'
            )
        }),
    )

    # Agregar acciones personalizadas
    actions = ['marcar_como_activa', 'marcar_como_inactiva']

    def marcar_como_activa(self, request, queryset):
        """Acción para marcar películas seleccionadas como activas"""
        queryset.update(activa=True)
        self.message_user(request, f"{queryset.count()} película(s) marcada(s) como activa(s)")

    marcar_como_activa.short_description = "Marcar películas seleccionadas como ACTIVAS"

    def marcar_como_inactiva(self, request, queryset):
        """Acción para marcar películas seleccionadas como inactivas"""
        queryset.update(activa=False)
        self.message_user(request, f"{queryset.count()} película(s) marcada(s) como inactiva(s)")

    marcar_como_inactiva.short_description = "Marcar películas seleccionadas como INACTIVAS"
