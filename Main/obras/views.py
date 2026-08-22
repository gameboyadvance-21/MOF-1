from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ObraForm
from .models import Obra


# ============================================================
# PÁGINA PRINCIPAL
# ============================================================

def inicio(request):

    total_obras = Obra.objects.count()

    obras_ejecucion = Obra.objects.filter(
        estado=Obra.ESTADO_EN_EJECUCION
    ).count()

    obras_finalizadas = Obra.objects.filter(
        estado=Obra.ESTADO_FINALIZADA
    ).count()

    obras_pendientes = Obra.objects.filter(
        estado=Obra.ESTADO_PENDIENTE
    ).count()

    contexto = {
        "total_obras": total_obras,
        "obras_ejecucion": obras_ejecucion,
        "obras_finalizadas": obras_finalizadas,
        "obras_pendientes": obras_pendientes,
    }

    return render(
        request,
        "obras/inicio.html",
        contexto
    )


# ============================================================
# LISTA DE OBRAS
# ============================================================

def lista_obras(request):

    busqueda = request.GET.get("buscar", "")

    obras = Obra.objects.all().order_by("-id")

    if busqueda:

        obras = obras.filter(
            nombre__icontains=busqueda
        ) | obras.filter(
            expediente__icontains=busqueda
        ) | obras.filter(
            ubicacion__icontains=busqueda
        )

    paginator = Paginator(obras, 10)

    numero_pagina = request.GET.get("pagina")

    obras_pagina = paginator.get_page(numero_pagina)

    contexto = {
        "obras": obras_pagina,
        "busqueda": busqueda,
    }

    return render(
        request,
        "obras/lista.html",
        contexto
    )


# ============================================================
# DETALLE DE UNA OBRA
# ============================================================

def detalle_obra(request, id):

    obra = get_object_or_404(
        Obra,
        id=id
    )

    contexto = {
        "obra": obra,
    }

    return render(
        request,
        "obras/detalle.html",
        contexto
    )


# ============================================================
# CREAR UNA OBRA
# ============================================================

def crear_obra(request):

    if request.method == "POST":

        formulario = ObraForm(request.POST)

        if formulario.is_valid():

            obra = formulario.save()

            return redirect(
                "detalle_obra",
                id=obra.id
            )

    else:

        formulario = ObraForm()


    contexto = {
        "form": formulario,
    }

    return render(
        request,
        "obras/crear.html",
        contexto
    )


# ============================================================
# EDITAR UNA OBRA
# ============================================================

def editar_obra(request, id):

    obra = get_object_or_404(
        Obra,
        id=id
    )

    if request.method == "POST":

        formulario = ObraForm(
            request.POST,
            instance=obra
        )

        if formulario.is_valid():

            formulario.save()

            return redirect(
                "detalle_obra",
                id=obra.id
            )

    else:

        formulario = ObraForm(
            instance=obra
        )


    contexto = {
        "form": formulario,
        "obra": obra,
    }

    return render(
        request,
        "obras/editar.html",
        contexto
    )