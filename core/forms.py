from django import forms
from .models import Cultivo

class PrediccionForm(forms.Form):
    cultivo = forms.ModelChoiceField(queryset=Cultivo.objects.all())
    temperatura = forms.FloatField(label='Temperatura (°C)')
    humedad_previa = forms.FloatField(label='Humedad Previa (%)')


