from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.bus_stop import BusStopCreate, BusStopResponse
from app.services.bus_stop_service import (
    create_bus_stop,
    get_all_bus_stops,
    get_bus_stop_by_id,
)

router = APIRouter(prefix="/transport", tags=["Bus Stops"])


@router.post("/stops", response_model=BusStopResponse, status_code=201)
def add_bus_stop(stop: BusStopCreate, db: Session = Depends(get_db)):
    try:
        return create_bus_stop(db, stop)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.get("/stops", response_model=list[BusStopResponse])
def read_all_bus_stops(db: Session = Depends(get_db)):
    return get_all_bus_stops(db)


@router.get("/stops/{stop_id}", response_model=BusStopResponse)
def read_bus_stop(stop_id: str, db: Session = Depends(get_db)):
    stop = get_bus_stop_by_id(db, stop_id)

    if stop is None:
        raise HTTPException(status_code=404, detail="Bus stop not found")

    return stop
