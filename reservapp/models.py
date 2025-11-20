from django.db import models
from datetime import timedelta

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Reserva(models.Model):
    rut = models.CharField(max_length=12)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    hora_inicio = models.DateTimeField()
    hora_termino = models.DateTimeField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.hora_termino:
            self.hora_termino = self.hora_inicio + timedelta(hours=2)

        super().save(*args, **kwargs)

        from django.utils import timezone
        ahora = timezone.now()
        if ahora >= self.hora_termino:
            self.sala.disponible = True
        else:
            self.sala.disponible = False
        self.sala.save()

    def __str__(self):
        return f"{self.rut} reservó {self.sala.nombre}"
