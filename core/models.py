from django.db import models
from django.contrib.auth.models import User

class Cultivo(models.Model):
    TIPO_CULTIVO = [
        ('Maíz', 'Maíz'),
        ('Papa', 'Papa'),
        ('Tomate', 'Tomate'),
        ('Cafe', 'Cafe'),
        ('Otro', 'Otro'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length= 50, choices=TIPO_CULTIVO)
    fecha_siembra = models.DateField()
    area_m2 = models.FloatField(help_text="Área en metros cuadrados")
    usuario = models.ForeignKey('auth.User', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre}({self.tipo})"
    
class SensorData(models.Model):
    cultivo = models.ForeignKey(Cultivo, on_delete=models.CASCADE)
    temperatura = models.FloatField()
    humedad = models.FloatField()
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sensor Data {self.id} - {self.cultivo.nombre}"
    
class Prediction(models.Model):
    cultivo = models.ForeignKey(Cultivo, on_delete=models.CASCADE)
    fecha_prediccion = models.DateTimeField(auto_now_add=True)
    valor_predicho = models.FloatField(help_text="Valor predicho por el modelo")
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"{self.cultivo.nombre} - {self.valor_predicho:.2f}% ({self.usuario})"
