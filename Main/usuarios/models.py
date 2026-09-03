from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):

    # ========================================================
    # RESOLUCIÓN DE CONFLICTOS CON AUTH DE DJANGO
    # ========================================================
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='usuario_set',
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='usuario_permissions_set',
        blank=True
    )

    # ========================================================
    # ROLES DE M.O.F.
    # ========================================================
    ROL_ADMINISTRADOR = "ADMINISTRADOR"
    ROL_SUPERVISOR = "SUPERVISOR"
    ROL_INSPECTOR = "INSPECTOR"
    ROL_ADMINISTRATIVO = "ADMINISTRATIVO"
    ROL_CONSULTA = "CONSULTA"

    ROLES = [
        (ROL_ADMINISTRADOR, "Administrador"),
        (ROL_SUPERVISOR, "Supervisor de obra"),
        (ROL_INSPECTOR, "Inspector de obra"),
        (ROL_ADMINISTRATIVO, "Administrativo"),
        (ROL_CONSULTA, "Consulta"),
    ]

    # ========================================================
    # INFORMACIÓN PERSONAL
    # ========================================================
    dni = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        null=True
    )

    telefono = models.CharField(
        max_length=30,
        blank=True
    )

    # ========================================================
    # INFORMACIÓN LABORAL
    # ========================================================
    cargo = models.CharField(
        max_length=100,
        blank=True
    )

    area = models.CharField(
        max_length=100,
        blank=True
    )

    rol = models.CharField(
        max_length=20,
        choices=ROLES,
        default=ROL_CONSULTA
    )

    # ========================================================
    # ESTADO DEL USUARIO
    # ========================================================
    activo = models.BooleanField(
        default=True
    )

    # ========================================================
    # REPRESENTACIÓN
    # ========================================================
    def __str__(self):
        nombre_completo = self.get_full_name()
        if nombre_completo:
            return nombre_completo
        return self.username