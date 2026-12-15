from fastapi import APIRouter

router = APIRouter(prefix="/transport", tags=["Crowd Prediction"])


@router.get("/crowd")
def predict_crowd(bus_id: str, current_passengers: int, bus_capacity: int):
    if current_passengers < 0 or bus_capacity <= 0:
        return {"error": "Invalid passenger count or bus capacity"}

    if current_passengers > bus_capacity:
        return {"error": "Passenger count cannot exceed bus capacity"}

    occupancy_percentage = (current_passengers / bus_capacity) * 100

    if occupancy_percentage < 40:
        crowd_status = "Low"
    elif occupancy_percentage < 75:
        crowd_status = "Moderate"
    else:
        crowd_status = "High"

    return {
        "message": "TRAVELIQ Passenger Crowd Prediction",
        "bus_id": bus_id,
        "current_passengers": current_passengers,
        "bus_capacity": bus_capacity,
        "occupancy_percentage": round(occupancy_percentage, 2),
        "crowd_status": crowd_status,
    }
    