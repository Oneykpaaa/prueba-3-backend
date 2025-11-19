from django.db import models
from django.utils import timezone
from datetime import timedelta
from django.core.exceptions import ValidationError


def validar_rut(value):
    if not value.isdigit() or len(value) != 9:
        raise ValidationError("El RUT debe tener 9 dígitos.")


def default_fecha_termino():
    return timezone.now() + timedelta(hours=2)


class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad_maxima = models.PositiveIntegerField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Reserva(models.Model):
    rut = models.CharField(max_length=9, validators=[validar_rut])
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE, related_name="reservas")
    fecha_inicio = models.DateTimeField(default=timezone.now)
    fecha_termino = models.DateTimeField(default=default_fecha_termino)

    def save(self, *args, **kwargs):
        if self.fecha_termino > self.fecha_inicio + timedelta(hours=2):
            self.fecha_termino = self.fecha_inicio + timedelta(hours=2)

        self.sala.disponible = False
        self.sala.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Reserva {self.sala.nombre} - {self.rut}"
