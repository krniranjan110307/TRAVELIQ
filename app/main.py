from fastapi import FastAPI
from app.api.routes.transport import router as transport_router
from app.api.routes.bus_stops import router as bus_stops_router
from app.api.routes.buses import router as buses_router
from app.api.routes.bus_location import router as bus_location_router
from app.api.routes.eta import router as eta_router
from app.api.routes.crowd_prediction import router as crowd_prediction_router
from app.api.routes.route_recommendation import router as route_recommendation_router

app = FastAPI(
    title="TRAVELIQ API",
    description="Smart Public Transportation System",
    version="1.0.0",
)

app.include_router(transport_router)
app.include_router(bus_stops_router)
app.include_router(buses_router)
app.include_router(bus_location_router)
app.include_router(eta_router)
app.include_router(crowd_prediction_router)
app.include_router(route_recommendation_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to TRAVELIQ",
        "status": "Backend is running successfully",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
