from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.landing_page.router import router as landing_router

app = FastAPI(title="RISKKO API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
    allow_credentials=True,
)

app.include_router(landing_router, prefix="/landing", tags=["landing"])


@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.environment}
