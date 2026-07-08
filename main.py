from fastapi import FastAPI,HTTPException,status,Depends
from sqlalchemy.orm import Session
from database import get_db
from sqlalchemy import text 
from shipment_service import get_all_shipment,update_shipment
from schemas import UpdateShipment,ShipmentResponse
app = FastAPI()

@app.get('/test')
def test_connetion(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message":"Success"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@app.get('/shipments')
def get_shipments(db:Session = Depends(get_db)):
    list_shipment = get_all_shipment(db)
    data = [ShipmentResponse.model_validate(item) for item in list_shipment]
    return {
        'message':'Success',
        'data':data
    }

@app.put('/shipments/{shipment_id}')
def update_shipment_func(shipment_id:int,update:UpdateShipment,db:Session = Depends(get_db)):
    shipment = update_shipment(db,shipment_id,update)
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found."
        )
    return {
        "message":"Success",
        "data":shipment
    }

