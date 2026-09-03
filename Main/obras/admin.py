from django.contrib import admin
from .models import Obra


@admin.register(Obra)
class ObraAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "nombre",
        "expediente",
        "estado",
        "presupuesto",
    )

    search_fields = (
        "nombre",
        "expediente",
        "ubicacion",
    )

    list_filter = (
        "estado",
    )