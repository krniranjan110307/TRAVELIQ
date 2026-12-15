from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.bus_location import BusLocationCreate, BusLocationResponse
from app.services.bus_location_service import (
    create_bus_location,
    get_all_bus_locations,
    get_latest_bus_location,
)

router = APIRouter(prefix="/transport", tags=["Bus Location"])


@router.post("/bus-location", response_model=BusLocationResponse, status_code=201)
def add_bus_location(location: BusLocationCreate, db: Session = Depends(get_db)):
    try:
        return create_bus_location(db, location)

    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.get("/bus-location", response_model=list[BusLocationResponse])
def read_all_bus_locations(db: Session = Depends(get_db)):
    return get_all_bus_locations(db)


@router.get("/bus-location/{bus_id}", response_model=BusLocationResponse)
def read_latest_location(bus_id: str, db: Session = Depends(get_db)):
    location = get_latest_bus_location(db, bus_id)

    if location is None:
        raise HTTPException(status_code=404, detail="Bus location not found")

    return location
