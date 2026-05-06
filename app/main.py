from fastapi import FastAPI
from app.schemas import SaleInput, PredictionOutput
from app.ml_model import load_model, predict

app = FastAPI(title="ML Sales API", version="1.0.0")

@app.on_event("startup")
def startup_event():
    load_model()

@app.get("/")
def root():
    return {"mensaje": "API de predicción de ventas funcionando"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictionOutput)
def make_prediction(sale: SaleInput):
    predicted_total = predict(sale.quantity, sale.price)
    return PredictionOutput(
        product=sale.product,
        quantity=sale.quantity,
        price=sale.price,
        predicted_total=predicted_total,
        message=f"El total predicho para {sale.product} es ${predicted_total}"
    )