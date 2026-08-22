from django.core.paginator import Paginator
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404, redirect, render

from .forms import UsuarioForm


Usuario = get_user_model()


# ============================================================
# LISTA DE USUARIOS
# ============================================================

def lista_usuarios(request):

    busqueda = request.GET.get("buscar", "")

    usuarios = Usuario.objects.all().order_by("last_name", "first_name")

    if busqueda:

        usuarios = usuarios.filter(
            username__icontains=busqueda
        ) | usuarios.filter(
            first_name__icontains=busqueda
        ) | usuarios.filter(
            last_name__icontains=busqueda
        ) | usuarios.filter(
            dni__icontains=busqueda
        )


    paginator = Paginator(usuarios, 10)

    numero_pagina = request.GET.get("pagina")

    usuarios_pagina = paginator.get_page(numero_pagina)


    contexto = {
        "usuarios": usuarios_pagina,
        "busqueda": busqueda,
    }


    return render(
        request,
        "usuarios/lista.html",
        contexto
    )


# ============================================================
# CREAR USUARIO
# ============================================================

def crear_usuario(request):

    if request.method == "POST":

        formulario = UsuarioForm(request.POST)

        if formulario.is_valid():

            usuario = formulario.save()

            return redirect(
                "detalle_usuario",
                id=usuario.id
            )

    else:

        formulario = UsuarioForm()


    contexto = {
        "form": formulario,
    }


    return render(
        request,
        "usuarios/crear.html",
        contexto
    )


# ============================================================
# DETALLE DE USUARIO
# ============================================================

def detalle_usuario(request, id):

    usuario = get_object_or_404(
        Usuario,
        id=id
    )


    contexto = {
        "usuario": usuario,
    }


    return render(
        request,
        "usuarios/detalle.html",
        contexto
    )


# ============================================================
# EDITAR USUARIO
# ============================================================

def editar_usuario(request, id):

    usuario = get_object_or_404(
        Usuario,
        id=id
    )


    if request.method == "POST":

        formulario = UsuarioForm(
            request.POST,
            instance=usuario
        )

        if formulario.is_valid():

            formulario.save()

            return redirect(
                "detalle_usuario",
                id=usuario.id
            )

    else:

        formulario = UsuarioForm(
            instance=usuario
        )


    contexto = {
        "form": formulario,
        "usuario": usuario,
    }


    return render(
        request,
        "usuarios/editar.html",
        contexto
    )