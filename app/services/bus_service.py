from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.bus import Bus
from app.schemas.bus import BusCreate


def create_bus(db: Session, bus: BusCreate):
    db_bus = Bus(
        bus_id=bus.bus_id,
        registration_number=bus.registration_number,
        bus_type=bus.bus_type,
        capacity=bus.capacity,
    )

    try:
        db.add(db_bus)
        db.commit()
        db.refresh(db_bus)
        return db_bus

    except IntegrityError:
        db.rollback()
        raise ValueError("Bus ID or registration number already exists")


def get_all_buses(db: Session):
    return db.query(Bus).all()


def get_bus_by_id(db: Session, bus_id: str):
    return db.query(Bus).filter(Bus.bus_id == bus_id).first()
