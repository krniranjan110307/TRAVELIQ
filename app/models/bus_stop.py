
from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base


class BusStop(Base):
    __tablename__ = "bus_stops"

    id = Column(Integer, primary_key=True, index=True)
    stop_id = Column(String, unique=True, nullable=False, index=True)
    stop_name = Column(String, nullable=False)
    city = Column(String, nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
