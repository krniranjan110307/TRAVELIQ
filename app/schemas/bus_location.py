from pydantic import BaseModel, ConfigDict


class BusLocationCreate(BaseModel):
    bus_id: str
    latitude: float
    longitude: float
    location_name: str | None = None


class BusLocationResponse(BaseModel):
    id: int
    bus_id: str
    latitude: float
    longitude: float
    location_name: str | None = None

    model_config = ConfigDict(from_attributes=True)
