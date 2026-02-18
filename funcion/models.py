from django.db import models
from pelicula.models import Pelicula


class Funcion(models.Model):
    """
    Modelo que representa una función de cine para una película específica
    """
    # Estados posibles para una función
    ESTADOS = [
        ('DISPONIBLE', 'Disponible'),
        ('AGOTADA', 'Agotada'),
        ('CANCELADA', 'Cancelada'),
        ('EN_PROGRESO', 'En progreso'),
        ('FINALIZADA', 'Finalizada'),
    ]

    # ForeignKey a Pelicula (Una película tiene muchas funciones)
    pelicula = models.ForeignKey(
        Pelicula,
        on_delete=models.CASCADE,
        related_name='funciones',
        verbose_name="Película",
        help_text="Película que se proyecta en esta función"
    )

    hora = models.DateTimeField(
        verbose_name="Fecha y hora de la función",
        help_text="Fecha y hora programada para la función"
    )

    precio = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        verbose_name="Precio (S/.)",
        help_text="Precio de la entrada en soles"
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='DISPONIBLE',
        verbose_name="Estado",
        help_text="Estado actual de la función"
    )

    sala = models.CharField(
        max_length=10,
        verbose_name="Sala",
        default="Sala 1",
        help_text="Número o nombre de la sala"
    )

    capacidad_total = models.PositiveIntegerField(
        default=60,
        verbose_name="Capacidad total",
        help_text="Número total de asientos disponibles"
    )

    class Meta:
        verbose_name = "Función"
        verbose_name_plural = "Funciones"
        ordering = ['hora', 'sala']
        # Una película no puede tener dos funciones en la misma sala a la misma hora
        unique_together = ['pelicula', 'sala', 'hora']

    def __str__(self):
        return f"{self.pelicula.titulo} - {self.hora.strftime('%d/%m/%Y %H:%M')} - {self.sala}"

    def asientos_disponibles(self):
        """Calcula cuántos asientos están disponibles"""
        entradas_vendidas = self.entradas.filter(estado='VENDIDA').count()
        return self.capacidad_total - entradas_vendidas

