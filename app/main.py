from fastapi import FastAPI
from app.schemas import SaleInput, PredictionOutput
from app.ml_model import load_model, predict

app = FastAPI(title="ML Sales API", version="1.0.0")

@app.on_event("startup")
def startup_event():
    load_model()

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import SaleInput, PredictionOutput
from app.ml_model import load_model, predict
from app.database import get_db, engine
from app.models import Base, Sale
from app.insights import get_insights
from app.auth import verify_api_key

Base.metadata.create_all(bind=engine)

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
def make_prediction(sale: SaleInput, api_key: str = Depends(verify_api_key)):
    predicted_total = predict(sale.quantity, sale.price)
    return PredictionOutput(
        product=sale.product,
        quantity=sale.quantity,
        price=sale.price,
        predicted_total=predicted_total,
        message=f"El total predicho para {sale.product} es ${predicted_total}"
    )

@app.post("/sales")
def create_sale(sale: SaleInput, db: Session = Depends(get_db), api_key: str = Depends(verify_api_key)):
    predicted_total = predict(sale.quantity, sale.price)
    db_sale = Sale(
        product=sale.product,
        quantity=sale.quantity,
        price=sale.price,
        total=predicted_total
    )
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

@app.get("/insights")
def insights(db: Session = Depends(get_db), api_key: str = Depends(verify_api_key)):
    return get_insights(db)