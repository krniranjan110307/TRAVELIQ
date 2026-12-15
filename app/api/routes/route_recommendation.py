from fastapi import APIRouter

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
def recommend_route(source: str, destination: str):

    recommendations = [
        route
        for route in sample_routes
        if route["source"].lower() == source.lower()
        and route["destination"].lower() == destination.lower()
    ]

    if not recommendations:
        return {
            "message": "No direct route found",
            "source": source,
            "destination": destination,
        }

    best_route = min(
        recommendations, key=lambda route: route["estimated_duration_minutes"]
    )

    return {
        "message": "Best route recommendation",
        "source": source,
        "destination": destination,
        "recommended_route": best_route,
    }
