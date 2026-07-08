from sqlalchemy.orm import Session
from models import ShipmentModel
from schemas import UpdateShipment,CreateShipment

def create_shipment(db:Session,new_shipment:CreateShipment):
    db_shipment = ShipmentModel(**new_shipment.model_dump())
    db.add(db_shipment)
    db.commit()
    db.refresh(db_shipment)
    return db_shipment

def get_all_shipment(db:Session):
    db_shipment = db.query(ShipmentModel).all()
    return db_shipment

def update_shipment(db:Session,shipment_id:int,update_class:UpdateShipment):
    db_shipment = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()
    if not db_shipment:
        return None
    for key , value in update_class.model_dump(exclude_unset=True).items():
        setattr(db_shipment,key,value)
    db.commit()
    db.refresh(db_shipment)
    return db_shipment
    