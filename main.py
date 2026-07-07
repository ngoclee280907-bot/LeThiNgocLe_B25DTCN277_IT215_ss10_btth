from fastapi import FastAPI, status, HTTPException, Depends
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from model import ShipmentModel
import service

Base.metadata.create_all(bind=engine)
app = FastAPI()
@app.post("/shipments", status_code=status.HTTP_201_CREATED)
def create_shipment(
    tracking_number: str,
    db: Session = Depends(get_db)
):
    shipment = service.get_shipment_by_tracking_number(db, tracking_number)
    if shipment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã vận đơn này đã được khởi tạo trước đó"
        )
    service.create_shipment(db, tracking_number)
    return {"message": "Tạo vận đơn thành công", "tracking_number": tracking_number}

@app.get("/shipments", status_code=status.HTTP_200_OK)
def get_all_shipments(
    db: Session = Depends(get_db)
):
    shipments = service.get_all_shipments(db)
    return shipments
