from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.bus import BusCreate, BusResponse
from app.services.bus_service import create_bus, get_all_buses, get_bus_by_id

router = APIRouter(prefix="/transport", tags=["Buses"])


@router.post("/buses", response_model=BusResponse, status_code=201)
def add_bus(bus: BusCreate, db: Session = Depends(get_db)):
    try:
        return create_bus(db, bus)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.get("/buses", response_model=list[BusResponse])
def read_all_buses(db: Session = Depends(get_db)):
    return get_all_buses(db)


@router.get("/buses/{bus_id}", response_model=BusResponse)
def read_bus(bus_id: str, db: Session = Depends(get_db)):
    bus = get_bus_by_id(db, bus_id)

    if bus is None:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail="Bus not found")

    return bus
