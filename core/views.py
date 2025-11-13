from django.shortcuts import render
from django.db.models import Avg, Count
from .forms import PrediccionForm
from .models import Prediction
import joblib
import numpy as np
import os

def predecir_humedad(request):
    resultado = None
    if request.method == 'POST':
        form = PrediccionForm(request.POST)
        if form.is_valid():
            cultivo = form.cleaned_data['cultivo']
            temperatura = form.cleaned_data['temperatura']
            humedad_previa = form.cleaned_data['humedad_previa']

            #cargar modelo
            model_path = os.path.join(os.path.dirname(__file__), 'ml\\modelo_humedad.pkl')
            model = joblib.load(model_path)

            #vector entrada(ejemplo)
            X = np.array([[temperatura, humedad_previa,0,0,0]])

            pred = model.predict(X)[0]

            # Guardar prediccion

            Prediction.objects.create(
                cultivo=cultivo,
                valor_predicho=pred,
                usuario=request.user
            )

            resultado = round(pred, 2)
    else:
        form = PrediccionForm()

    return render(request, 'predict_form.html', {'form':form, 'resultado': resultado})

def dashboard(request):
    #datos agregados
    predicciones = Prediction.objects.filter(usuario=request.user).order_by('-fecha_prediccion')[:50]

    #promedios
    data_agrupada = (
        Prediction.objects.values('cultivo__nombre')
        .annotate(promedio=Avg('valor_predicho'), cantidad=Count('id'))
        .order_by('cultivo__nombre')
    )

    labels = [d['cultivo__nombre'] for d in data_agrupada]
    valores = [round(d['promedio'], 2)  for d in data_agrupada]

    contexto = {
        'predicciones' : predicciones,
        'labels': str(labels),
        'valores': str(valores),
    }

    return render(request, 'dashboard.html', contexto)