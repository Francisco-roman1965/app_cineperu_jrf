from django.db import models
from funcion.models import Funcion
import uuid


class Entrada(models.Model):
    """
    Modelo que representa una entrada vendida para una función específica
    """
    # Estados posibles para una entrada
    ESTADOS = [
        ('VENDIDA', 'Vendida'),
        ('RESERVADA', 'Reservada'),
        ('CANCELADA', 'Cancelada'),
        ('UTILIZADA', 'Utilizada'),
    ]

    # ForeignKey a Funcion (Una función tiene muchas entradas)
    funcion = models.ForeignKey(
        Funcion,
        on_delete=models.CASCADE,
        related_name='entradas',
        verbose_name="Función",
        help_text="Función para la cual se vendió esta entrada"
    )

    codigo = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Código de entrada",
        help_text="Código único de la entrada"
    )

    asiento = models.CharField(
        max_length=5,
        verbose_name="Número de asiento",
        help_text="Identificador del asiento (ej: A1, B12)"
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='VENDIDA',
        verbose_name="Estado",
        help_text="Estado actual de la entrada"
    )

    fecha_venta = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de venta",
        help_text="Fecha y hora en que se realizó la venta"
    )

    precio_pagado = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        verbose_name="Precio pagado (S/.)",
        help_text="Precio final pagado por la entrada"
    )

    class Meta:
        verbose_name = "Entrada"
        verbose_name_plural = "Entradas"
        ordering = ['-fecha_venta', 'asiento']
        # Una función no puede tener dos entradas con el mismo asiento
        unique_together = ['funcion', 'asiento']

    def __str__(self):
        return f"Entrada {self.codigo} - {self.asiento} - {self.funcion.pelicula.titulo}"

    def save(self, *args, **kwargs):
        """Genera un código único si no se proporciona uno"""
        if not self.codigo:
            # Genera un código basado en UUID pero más legible
            self.codigo = f"ENT-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
