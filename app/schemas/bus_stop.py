from pydantic import BaseModel, ConfigDict


class BusStopCreate(BaseModel):
    stop_id: str
    stop_name: str
    city: str
    latitude: float | None = None
    longitude: float | None = None


class BusStopResponse(BaseModel):
    id: int
    stop_id: str
    stop_name: str
    city: str
    latitude: float | None = None
    longitude: float | None = None

    model_config = ConfigDict(from_attributes=True)
