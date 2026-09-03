from django.urls import path

from . import views


urlpatterns = [

    # Página principal
    path(
        "",
        views.inicio,
        name="inicio"
    ),

    # Lista de obras
    path(
        "obras/",
        views.lista_obras,
        name="lista_obras"
    ),

    # Crear una obra
    path(
        "obras/crear/",
        views.crear_obra,
        name="crear_obra"
    ),

    # Detalle de una obra
    path(
        "obras/<int:id>/",
        views.detalle_obra,
        name="detalle_obra"
    ),

    # Editar una obra
    path(
        "obras/<int:id>/editar/",
        views.editar_obra,
        name="editar_obra"
    ),

]