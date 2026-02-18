from django.db import models
from entrada.models import Entrada


class Snack(models.Model):
    """
    Modelo que representa un producto de snack disponible en el cine
    """
    nombre = models.CharField(
        max_length=100,
        verbose_name="Nombre del snack",
        help_text="Nombre del producto"
    )

    descripcion = models.TextField(
        verbose_name="Descripción",
        blank=True,
        help_text="Descripción detallada del producto"
    )

    precio_base = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Precio base (S/.)",
        help_text="Precio regular del snack"
    )

    disponible = models.BooleanField(
        default=True,
        verbose_name="¿Disponible?",
        help_text="Indica si el snack está disponible para la venta"
    )

    categoria = models.CharField(
        max_length=50,
        choices=[
            ('CANCHA', 'Cancha'),
            ('GASEOSA', 'Gaseosa'),
            ('GOLOSINA', 'Golosina'),
            ('COMBO', 'Combo'),
            ('OTRO', 'Otro'),
        ],
        default='OTRO',
        verbose_name="Categoría"
    )

    imagen = models.ImageField(
        upload_to='snacks/',
        verbose_name="Imagen",
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = "Snack"
        verbose_name_plural = "Snacks"
        ordering = ['categoria', 'nombre']

    def __str__(self):
        return f"{self.nombre} - S/.{self.precio_base}"


class SnackPorEntrada(models.Model):
    """
    Modelo intermedio que relaciona snacks con entradas (Many-to-Many con datos extra)
    Una entrada puede tener múltiples snacks
    Un snack puede estar en múltiples entradas
    """
    # ForeignKey a Entrada (Una entrada puede tener muchos snacks)
    entrada = models.ForeignKey(
        Entrada,
        on_delete=models.CASCADE,
        related_name='snacks_comprados',
        verbose_name="Entrada",
        help_text="Entrada asociada a esta compra de snack"
    )

    # ForeignKey a Snack (Un snack puede estar en muchas entradas)
    snack = models.ForeignKey(
        Snack,
        on_delete=models.PROTECT,  # PROTECT para no eliminar snacks con ventas
        related_name='ventas',
        verbose_name="Snack",
        help_text="Snack comprado"
    )

    cantidad = models.PositiveIntegerField(
        default=1,
        verbose_name="Cantidad",
        help_text="Número de unidades compradas"
    )

    precio_unitario = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Precio unitario (S/.)",
        help_text="Precio pagado por unidad al momento de la compra"
    )

    fecha_compra = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de compra"
    )

    class Meta:
        verbose_name = "Snack por Entrada"
        verbose_name_plural = "Snacks por Entrada"
        ordering = ['-fecha_compra']

    def __str__(self):
        return f"{self.cantidad}x {self.snack.nombre} - Entrada: {self.entrada.codigo}"

    @property
    def subtotal(self):
        """Calcula el subtotal para esta línea de snack"""
        return self.cantidad * self.precio_unitario