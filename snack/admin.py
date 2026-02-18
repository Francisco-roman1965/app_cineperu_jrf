from django.contrib import admin
from .models import Snack, SnackPorEntrada


# Versión SIMPLIFICADA - Sin acciones personalizadas
@admin.register(Snack)
class SnackAdmin(admin.ModelAdmin):
    """
    Configuración simplificada del panel de administración
    """
    list_display = ('id', 'nombre', 'categoria', 'precio_base', 'disponible')
    list_filter = ('categoria', 'disponible')
    search_fields = ('nombre',)

    # SIN ACCIONES PERSONALIZADAS - solo las acciones por defecto


# Versión SIMPLIFICADA para SnackPorEntrada
@admin.register(SnackPorEntrada)
class SnackPorEntradaAdmin(admin.ModelAdmin):
    """
    Configuración simplificada
    """
    list_display = ('id', 'entrada', 'snack', 'cantidad', 'precio_unitario')
    list_filter = ('snack__categoria',)

    # SIN ACCIONES PERSONALIZADAS
