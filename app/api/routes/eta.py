from fastapi import APIRouter, HTTPException, Query

router = APIRouter(prefix="/transport", tags=["ETA Prediction"])


@router.get("/eta")
def predict_eta(
    distance_km: float = Query(..., gt=0, description="Distance in kilometers"),
    average_speed_kmph: float = Query(30, gt=0, description="Average speed in km/h"),
):
    eta_minutes = (distance_km / average_speed_kmph) * 60

    return {
        "distance_km": distance_km,
        "average_speed_kmph": average_speed_kmph,
        "estimated_time_minutes": round(eta_minutes, 2),
        "message": "ETA calculated successfully",
    }
