from django.contrib import admin
from .models import Funcion


@admin.register(Funcion)
class FuncionAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Funcion
    """
    # Campos a mostrar en la lista de funciones
    list_display = (
        'id',
        'pelicula',
        'hora_formateada',
        'sala',
        'precio',
        'estado',
        'capacidad_total',
        'asientos_disponibles_actuales'
    )

    # Campos por los que se puede filtrar
    list_filter = (
        'estado',
        'sala',
        'pelicula__genero',
        'hora'
    )

    # Campos por los que se puede buscar
    search_fields = (
        'pelicula__titulo',
        'sala'
    )

    # Campos que serán links hacia la página de edición
    list_display_links = ('id', 'pelicula')

    # Ordenamiento por defecto
    ordering = ('hora', 'sala')

    # Paginación
    list_per_page = 25

    # Campos editables directamente en la lista
    list_editable = ('estado', 'precio')

    # Filtro por fecha (aparece en la parte superior)
    date_hierarchy = 'hora'

    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Información de la Película', {
            'fields': ('pelicula',)
        }),
        ('Detalles de la Función', {
            'fields': (
                'hora',
                'sala',
                'capacidad_total'
            )
        }),
        ('Precio y Estado', {
            'fields': (
                'precio',
                'estado'
            )
        }),
    )

    # Métodos personalizados para mostrar en list_display
    def hora_formateada(self, obj):
        """Formato legible de la hora"""
        return obj.hora.strftime('%d/%m/%Y %H:%M')

    hora_formateada.short_description = 'Fecha y Hora'
    hora_formateada.admin_order_field = 'hora'

    def asientos_disponibles_actuales(self, obj):
        """Muestra asientos disponibles con colores según disponibilidad"""
        disponibles = obj.asientos_disponibles()
        porcentaje = (disponibles / obj.capacidad_total) * 100

        if porcentaje > 50:
            color = 'green'
        elif porcentaje > 20:
            color = 'orange'
        else:
            color = 'red'

        return format_html(
            '<span style="color: {}; font-weight: bold;">{} / {}</span>',
            color,
            disponibles,
            obj.capacidad_total
        )

    asientos_disponibles_actuales.short_description = 'Asientos Disponibles'

    # Acciones personalizadas
    actions = ['marcar_como_agotada', 'marcar_como_disponible', 'aumentar_precio']

    def marcar_como_agotada(self, request, queryset):
        """Acción para marcar funciones como agotadas"""
        queryset.update(estado='AGOTADA')
        self.message_user(request, f"{queryset.count()} función(es) marcada(s) como AGOTADA(S)")

    marcar_como_agotada.short_description = "Marcar funciones seleccionadas como AGOTADAS"

    def marcar_como_disponible(self, request, queryset):
        """Acción para marcar funciones como disponibles"""
        queryset.update(estado='DISPONIBLE')
        self.message_user(request, f"{queryset.count()} función(es) marcada(s) como DISPONIBLE(S)")

    marcar_como_disponible.short_description = "Marcar funciones seleccionadas como DISPONIBLES"

    def aumentar_precio(self, request, queryset):
        """Acción para aumentar precio en S/. 2.00"""
        for funcion in queryset:
            funcion.precio += 2.00
            funcion.save()
        self.message_user(request, f"Precio aumentado para {queryset.count()} función(es)")

    aumentar_precio.short_description = "Aumentar precio en S/. 2.00"


# Importar format_html para los colores
from django.utils.html import format_html
