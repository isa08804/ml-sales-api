from fastapi import FastAPI

app = FastAPI(title="ML Sales API", version="1.0.0")

@app.get("/")
def root():
    return {"mensaje": "API de predicción de ventas funcionando"}

@app.get("/health")
def health():
    return {"status": "ok"}