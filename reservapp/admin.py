from django.contrib import admin
from .models import Sala, Reserva
from django.utils import timezone

class ReservaAdmin(admin.ModelAdmin):
    list_display = ('rut', 'sala', 'hora_inicio', 'hora_termino')

    actions = ['actualizar_disponibilidad']

    def actualizar_disponibilidad(self, request, queryset):
        for reserva in queryset:
            if timezone.now() >= reserva.hora_termino:
                reserva.sala.disponible = True
            else:
                reserva.sala.disponible = False
            reserva.sala.save()
    actualizar_disponibilidad.short_description = "Actualizar disponibilidad de salas según hora_termino"

admin.site.register(Sala)
admin.site.register(Reserva, ReservaAdmin)