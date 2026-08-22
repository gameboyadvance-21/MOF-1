from django.db import models


class Obra(models.Model):

    # ========================================================
    # ESTADOS DE LA OBRA
    # ========================================================

    ESTADO_PENDIENTE = "PENDIENTE"
    ESTADO_EN_EJECUCION = "EN_EJECUCION"
    ESTADO_FINALIZADA = "FINALIZADA"
    ESTADO_SUSPENDIDA = "SUSPENDIDA"
    ESTADO_CANCELADA = "CANCELADA"

    ESTADOS = [
        (ESTADO_PENDIENTE, "Pendiente"),
        (ESTADO_EN_EJECUCION, "En ejecución"),
        (ESTADO_FINALIZADA, "Finalizada"),
        (ESTADO_SUSPENDIDA, "Suspendida"),
        (ESTADO_CANCELADA, "Cancelada"),
    ]


    # ========================================================
    # INFORMACIÓN GENERAL
    # ========================================================

    nombre = models.CharField(
        max_length=200
    )

    expediente = models.CharField(
        max_length=100,
        unique=True
    )

    ubicacion = models.CharField(
        max_length=300
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default=ESTADO_PENDIENTE
    )

    descripcion = models.TextField(
        blank=True
    )


    # ========================================================
    # INFORMACIÓN ECONÓMICA
    # ========================================================

    presupuesto = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )


    # ========================================================
    # FECHAS
    # ========================================================

    fecha_inicio = models.DateField(
        null=True,
        blank=True
    )

    fecha_finalizacion = models.DateField(
        null=True,
        blank=True
    )


    # ========================================================
    # FECHAS DE REGISTRO
    # ========================================================

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )


    # ========================================================
    # REPRESENTACIÓN DEL OBJETO
    # ========================================================

    def __str__(self):

        return self.nombre