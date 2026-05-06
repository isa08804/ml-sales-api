from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import Sale

def get_insights(db: Session):
    total_ventas = db.query(func.count(Sale.id)).scalar()
    total_revenue = db.query(func.sum(Sale.total)).scalar()
    promedio_venta = db.query(func.avg(Sale.total)).scalar()
    venta_maxima = db.query(func.max(Sale.total)).scalar()
    venta_minima = db.query(func.min(Sale.total)).scalar()

    return {
        "total_ventas": total_ventas or 0,
        "total_revenue": round(total_revenue or 0, 2),
        "promedio_venta": round(promedio_venta or 0, 2),
        "venta_maxima": round(venta_maxima or 0, 2),
        "venta_minima": round(venta_minima or 0, 2),
        "mensaje": f"Resumen de {total_ventas or 0} ventas registradas"
    }