import numpy as np
from sklearn.linear_model import LinearRegression
import joblib
import os

model = None

def train_model():
    X = np.array([
        [1, 10.0],
        [2, 20.0],
        [3, 15.0],
        [5, 8.0],
        [10, 5.0],
        [4, 12.0],
        [7, 9.0],
        [2, 25.0],
    ])
    y = np.array([10.0, 40.0, 45.0, 40.0, 50.0, 48.0, 63.0, 50.0])

    modelo = LinearRegression()
    modelo.fit(X, y)
    joblib.dump(modelo, "model.pkl")
    return modelo

def load_model():
    global model
    if os.path.exists("model.pkl"):
        model = joblib.load("model.pkl")
    else:
        model = train_model()

def predict(quantity: int, price: float) -> float:
    global model
    if model is None:
        load_model()
    X = np.array([[quantity, price]])
    result = model.predict(X)
    return round(float(result[0]), 2)