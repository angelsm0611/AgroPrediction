from django.contrib import admin
from .models import Cultivo, SensorData, Prediction

admin.site.register(Cultivo)
admin.site.register(SensorData)
admin.site.register(Prediction)
