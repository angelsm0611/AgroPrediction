import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import joblib
import os

#simulacion de datos
np.random.seed(100)
n = 1000

tipos_cultivos = ['Maíz', 'Papa', 'Tomate', 'Cafe']
data = pd.DataFrame({
    'temperatura': np.random.uniform(15, 35, n),
    'humedad_previa': np.random.uniform(30, 90, n),
    'tipo_cultivo': np.random.choice(tipos_cultivos, n),
})

# codificacion tipo cultivo
data = pd.get_dummies(data, columns=['tipo_cultivo'], drop_first=True)

#Taget

data['humedad_objetivo'] = (
    0.5*data['temperatura'] * np.random.uniform(0.02, 0.04) +
    0.3*data['humedad_previa'] +
    np.random.normal(-5, 5, n)
)

# train
X = data.drop('humedad_objetivo', axis=1)
y = data['humedad_objetivo']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Guardar el modelo
model_path = os.path.join(os.path.dirname(__file__), 'modelo_humedad.pkl')
joblib.dump(model, model_path)
print(f"Modelo guardado en {model_path}")