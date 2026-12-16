from fastapi import APIRouter, Query, HTTPException

router = APIRouter(prefix="/transport", tags=["Route Recommendation"])

# Sample transport routes
sample_routes = [
    {
        "route_id": "TR001",
        "source": "Gandhipuram",
        "destination": "Ukkadam",
        "distance_km": 8,
        "estimated_duration_minutes": 25,
    },
    {
        "route_id": "TR002",
        "source": "Gandhipuram",
        "destination": "Singanallur",
        "distance_km": 12,
        "estimated_duration_minutes": 35,
    },
    {
        "route_id": "TR003",
        "source": "Ukkadam",
        "destination": "Singanallur",
        "distance_km": 10,
        "estimated_duration_minutes": 30,
    },
]


@router.get("/recommend-route")
def recommend_route(
    source: str = Query(..., min_length=1), destination: str = Query(..., min_length=1)
):
    source = source.strip()
    destination = destination.strip()

    if not source or not destination:
        raise HTTPException(
            status_code=422, detail="Source and destination cannot be empty"
        )

    if source.lower() == destination.lower():
        raise HTTPException(
            status_code=422, detail="Source and destination must be different"
        )

    recommendations = [
        route
        for route in sample_routes
        if route["source"].lower() == source.lower()
        and route["destination"].lower() == destination.lower()
    ]

    if not recommendations:
        raise HTTPException(status_code=404, detail="No direct route found")

    best_route = min(
        recommendations, key=lambda route: route["estimated_duration_minutes"]
    )

    return {
        "message": "Best route recommendation",
        "source": source,
        "destination": destination,
        "recommended_route": best_route,
    }
