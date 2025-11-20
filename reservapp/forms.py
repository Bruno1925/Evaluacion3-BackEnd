from django import forms
from .models import Reserva, Sala
import re

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut', 'sala', 'hora_inicio']
        widgets = {
            'hora_inicio': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['sala'].queryset = Sala.objects.filter(disponible=True)

    def rut_pro(self):
        rut = self.cleaned_data.get('rut')
        if not re.match(r'^\d{1,2}\.?\d{3}\.?\d{3}-[\dkK]$', rut):
            raise forms.ValidationError("El RUT debe tener el formato xx.xxx.xxx-x")
        return rut