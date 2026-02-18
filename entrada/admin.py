from django.contrib import admin
from .models import Entrada
from django.utils import timezone


@admin.register(Entrada)
class EntradaAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Entrada
    """
    # Campos a mostrar en la lista de entradas
    list_display = (
        'id',
        'codigo',
        'funcion_info',
        'asiento',
        'estado',
        'fecha_venta',
        'precio_pagado',
        'dias_desde_venta'
    )

    # Campos por los que se puede filtrar
    list_filter = (
        'estado',
        'funcion__pelicula__titulo',
        'funcion__sala',
        'fecha_venta'
    )

    # Campos por los que se puede buscar
    search_fields = (
        'codigo',
        'asiento',
        'funcion__pelicula__titulo'
    )

    # Campos que serán links hacia la página de edición
    list_display_links = ('id', 'codigo')

    # Ordenamiento por defecto
    ordering = ('-fecha_venta', 'asiento')

    # Paginación
    list_per_page = 30

    # Campos editables directamente en la lista
    list_editable = ('estado',)

    # Filtro por fecha
    date_hierarchy = 'fecha_venta'

    # Campos de solo lectura
    readonly_fields = ('codigo', 'fecha_venta')

    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Información de la Función', {
            'fields': ('funcion',)
        }),
        ('Detalles de la Entrada', {
            'fields': (
                'codigo',
                'asiento',
                'precio_pagado'
            )
        }),
        ('Estado de la Venta', {
            'fields': (
                'estado',
                'fecha_venta'
            )
        }),
    )

    # Métodos personalizados
    def funcion_info(self, obj):
        """Información resumida de la función"""
        return f"{obj.funcion.pelicula.titulo} - {obj.funcion.sala} - {obj.funcion.hora.strftime('%d/%m %H:%M')}"

    funcion_info.short_description = 'Función'
    funcion_info.admin_order_field = 'funcion__hora'

    def dias_desde_venta(self, obj):
        """Días transcurridos desde la venta"""
        dias = (timezone.now() - obj.fecha_venta).days
        if dias == 0:
            return 'Hoy'
        elif dias == 1:
            return 'Ayer'
        else:
            return f'{dias} días'

    dias_desde_venta.short_description = 'Días desde venta'

    # Acciones personalizadas
    actions = ['marcar_como_utilizada', 'marcar_como_cancelada', 'exportar_seleccionadas']

    def marcar_como_utilizada(self, request, queryset):
        """Acción para marcar entradas como utilizadas"""
        queryset.update(estado='UTILIZADA')
        self.message_user(request, f"{queryset.count()} entrada(s) marcada(s) como UTILIZADA(S)")

    marcar_como_utilizada.short_description = "Marcar entradas seleccionadas como UTILIZADAS"

    def marcar_como_cancelada(self, request, queryset):
        """Acción para marcar entradas como canceladas"""
        queryset.update(estado='CANCELADA')
        self.message_user(request, f"{queryset.count()} entrada(s) marcada(s) como CANCELADA(S)")

    marcar_como_cancelada.short_description = "Marcar entradas seleccionadas como CANCELADAS"

    def exportar_seleccionadas(self, request, queryset):
        """Acción para exportar entradas seleccionadas (simulada)"""
        self.message_user(request, f"Se exportaron {queryset.count()} entradas")

    exportar_seleccionadas.short_description = "Exportar entradas seleccionadas"


