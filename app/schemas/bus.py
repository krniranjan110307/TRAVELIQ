from pydantic import BaseModel, ConfigDict


class BusCreate(BaseModel):
    bus_id: str
    registration_number: str
    bus_type: str
    capacity: int


class BusResponse(BaseModel):
    id: int
    bus_id: str
    registration_number: str
    bus_type: str
    capacity: int

    model_config = ConfigDict(from_attributes=True)
