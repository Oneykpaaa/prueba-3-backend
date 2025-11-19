
from django import forms
from django.utils import timezone
from datetime import timedelta
from .models import Reserva, Sala

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut', 'sala'] 

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['sala'].queryset = Sala.objects.filter(disponible=True)

    def save(self, commit=True):
        reserva = super().save(commit=False)

        reserva.fecha_inicio = timezone.now()
        reserva.fecha_termino = reserva.fecha_inicio + timedelta(hours=2)

        if commit:
            reserva.save()
        return reserva
