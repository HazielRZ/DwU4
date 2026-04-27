from django import forms
from .models import Servicio

class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = ['nombre', 'descripcion', 'precio', 'foto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'id': 'input-nombre'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'id': 'input-desc', 'rows': 3}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'id': 'input-precio'}),
            'foto': forms.TextInput(attrs={'class': 'form-control', 'id': 'input-foto'}),
        }