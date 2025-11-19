from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Sala, Reserva
from .forms import ReservaForm

def inicio(request):
    salas = Sala.objects.all()

    for sala in salas:
        reserva = sala.reservas.last()
        if reserva and reserva.fecha_termino < timezone.now():
            sala.disponible = True
            sala.save()

    return render(request, "inicio.html", {"salas": salas})


def detalle_sala(request, sala_id):
    sala = get_object_or_404(Sala, pk=sala_id)

    reserva = None
    if not sala.disponible:
        reserva = sala.reservas.last()

        if reserva and reserva.fecha_termino < timezone.now():
            sala.disponible = True
            sala.save()
            reserva = None  

    return render(request, "detalle_sala.html", {
        "sala": sala,
        "reserva": reserva
    })


def crear_reserva(request, sala_id):
    sala = get_object_or_404(Sala, id=sala_id)

    if request.method == "POST":
        form = ReservaForm(request.POST)
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.sala = sala  
            reserva.save()       
            return redirect("inicio")
    else:
        form = ReservaForm()

    return render(request, "crear_reserva.html", {
        "form": form,
        "sala": sala
    })
