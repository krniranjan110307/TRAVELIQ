from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Bus(Base):
    __tablename__ = "buses"

    id = Column(Integer, primary_key=True, index=True)
    bus_id = Column(String, unique=True, nullable=False, index=True)
    registration_number = Column(String, unique=True, nullable=False)
    bus_type = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False)
