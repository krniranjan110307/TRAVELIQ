
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.bus_location import BusLocation
from app.models.bus import Bus
from app.schemas.bus_location import BusLocationCreate


def create_bus_location(db: Session, location: BusLocationCreate):
    # Check whether the bus exists
    bus = db.query(Bus).filter(
        Bus.bus_id == location.bus_id
    ).first()

    if bus is None:
        raise LookupError("Bus ID does not exist")

    db_location = BusLocation(
        bus_id=location.bus_id,
        latitude=location.latitude,
        longitude=location.longitude,
        location_name=location.location_name
    )

    try:
        db.add(db_location)
        db.commit()
        db.refresh(db_location)
        return db_location

    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to save bus location")


def get_all_bus_locations(db: Session):
    return db.query(BusLocation).all()


def get_latest_bus_location(db: Session, bus_id: str):
    return (
        db.query(BusLocation)
        .filter(BusLocation.bus_id == bus_id)
        .order_by(BusLocation.id.desc())
        .first()
    )

