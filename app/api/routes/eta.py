from fastapi import APIRouter

router = APIRouter(prefix="/transport", tags=["ETA Prediction"])


@router.get("/eta")
def predict_eta(distance_km: float, average_speed_kmph: float = 30):

    if distance_km < 0:
        return {"error": "Distance cannot be negative"}

    if average_speed_kmph <= 0:
        return {"error": "Average speed must be greater than zero"}

    travel_time_hours = distance_km / average_speed_kmph
    travel_time_minutes = travel_time_hours * 60

    return {
        "message": "TRAVELIQ ETA Prediction",
        "distance_km": distance_km,
        "average_speed_kmph": average_speed_kmph,
        "estimated_travel_time_minutes": round(travel_time_minutes, 2),
    }
