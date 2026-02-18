from django.db import models

# Create your models here.


class Pelicula(models.Model):
    """
    Modelo que representa una película en el cine
    """
    titulo = models.CharField(
        max_length=200,
        verbose_name="Título",
        help_text="Título completo de la película"
    )
    duracion_min = models.PositiveIntegerField(
        verbose_name="Duración (minutos)",
        help_text="Duración en minutos"
    )
    genero = models.CharField(
        max_length=100,
        verbose_name="Género",
        help_text="Género cinematográfico (Acción, Comedia, Drama, etc.)"
    )
    clasificacion = models.CharField(
        max_length=10,
        verbose_name="Clasificación",
        help_text="Clasificación por edad (APT, 14+, 18+, etc.)"
    )
    activa = models.BooleanField(
        default=True,
        verbose_name="¿Está en cartelera?",
        help_text="Indica si la película está actualmente en cartelera"
    )
    fecha_estreno = models.DateField(
        verbose_name="Fecha de estreno",
        null=True,
        blank=True
    )
    director = models.CharField(
        max_length=150,
        verbose_name="Director",
        blank=True
    )

    class Meta:
        verbose_name = "Película"
        verbose_name_plural = "Películas"
        ordering = ['-fecha_estreno', 'titulo']

    def __str__(self):
        return f"{self.titulo} ({self.clasificacion})"
