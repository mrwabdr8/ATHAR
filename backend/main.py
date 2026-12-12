from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from backend.database.connections import check_databases

from backend.routers.heritage import router as heritage_router
from backend.routers.auth import router as auth_router
from backend.routers.catalog import router as catalog_router
from backend.routers.bookings import router as bookings_router
from backend.routers.reviews import router as reviews_router
from backend.routers.search import router as search_router
from backend.routers.analytics import router as analytics_router
from backend.routers.planner import router as planner_router


app = FastAPI(
    title="ATHAR API",
    description="Palestinian Heritage Tourism Platform",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent


app.mount(
    "/assets",
    StaticFiles(
        directory=BASE_DIR / "frontend" / "assets"
    ),
    name="assets"
)


@app.get("/", tags=["General"])
def home():

    return {
        "application": "ATHAR",
        "message": "Welcome to ATHAR API"
    }


@app.get("/app", include_in_schema=False)
def frontend():

    return FileResponse(
        BASE_DIR / "frontend" / "index.html"
    )


@app.get("/health", tags=["System Health"])
def health():

    return {
        "status": "healthy",
        "service": "ATHAR Backend"
    }


@app.get("/health/databases", tags=["System Health"])
def database_health():

    results = check_databases()

    healthy = all(
        value == "connected"
        for value in results.values()
    )

    return JSONResponse(
        status_code=200 if healthy else 503,
        content={
            "status": "healthy" if healthy else "degraded",
            "databases": results
        }
    )


app.include_router(heritage_router)
app.include_router(auth_router)
app.include_router(catalog_router)
app.include_router(bookings_router)
app.include_router(reviews_router)
app.include_router(search_router)
app.include_router(analytics_router)
app.include_router(planner_router)