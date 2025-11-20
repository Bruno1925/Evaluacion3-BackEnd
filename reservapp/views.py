from django.shortcuts import render, get_object_or_404, redirect
from .models import Sala, Reserva
from .forms import ReservaForm

def main(request):
    salas = Sala.objects.all()
    return render(request, 'main.html', {'salas': salas})

def desc_sala(request, sala_id):
    sala = get_object_or_404(Sala, id=sala_id)
    reserva = Reserva.objects.filter(sala=sala).last()
    return render(request, 'salas.html', {'sala': sala, 'reserva': reserva})

def reservar(request):
    if request.method == "POST":
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        sala_id = request.GET.get('sala_id')
        if sala_id:
            form = ReservaForm(initial={'sala': sala_id})
        else:
            form = ReservaForm()
    return render(request, 'reservaciones.html', {'form': form})
