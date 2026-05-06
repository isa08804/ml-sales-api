from pydantic import BaseModel

class SaleInput(BaseModel):
    product: str
    quantity: int
    price: float

class PredictionOutput(BaseModel):
    product: str
    quantity: int
    price: float
    predicted_total: float
    message: str