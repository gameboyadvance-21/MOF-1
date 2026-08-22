from django.urls import path

from . import views


urlpatterns = [

    # Lista de usuarios
    path(
        "",
        views.lista_usuarios,
        name="lista_usuarios"
    ),

    # Crear usuario
    path(
        "crear/",
        views.crear_usuario,
        name="crear_usuario"
    ),

    # Detalle de usuario
    path(
        "<int:id>/",
        views.detalle_usuario,
        name="detalle_usuario"
    ),

    # Editar usuario
    path(
        "<int:id>/editar/",
        views.editar_usuario,
        name="editar_usuario"
    ),

]