from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.bus_stop import BusStop
from app.schemas.bus_stop import BusStopCreate


def create_bus_stop(db: Session, stop: BusStopCreate):
    db_stop = BusStop(
        stop_id=stop.stop_id,
        stop_name=stop.stop_name,
        city=stop.city,
        latitude=stop.latitude,
        longitude=stop.longitude,
    )

    try:
        db.add(db_stop)
        db.commit()
        db.refresh(db_stop)
        return db_stop

    except IntegrityError:
        db.rollback()
        raise ValueError("Bus stop ID already exists")


def get_all_bus_stops(db: Session):
    return db.query(BusStop).all()


def get_bus_stop_by_id(db: Session, stop_id: str):
    return db.query(BusStop).filter(BusStop.stop_id == stop_id).first()
