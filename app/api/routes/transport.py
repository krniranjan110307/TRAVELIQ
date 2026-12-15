
from fastapi import APIRouter

router = APIRouter(
    prefix="/transport",
    tags=["Transport"]
)

@router.get("/routes")
def get_transport_routes():
    return {
        "message": "TRAVELIQ Transport Routes API",
        "routes": [
            {
                "route_id": "TR001",
                "source": "Coimbatore",
                "destination": "Chennai",
                "distance_km": 500,
                "estimated_duration_hours": 8
            },
            {
                "route_id": "TR002",
                "source": "Coimbatore",
                "destination": "Salem",
                "distance_km": 165,
                "estimated_duration_hours": 3
            }
        ]
    }
