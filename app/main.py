from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.landing_page.router import router as landing_router

app = FastAPI(title="RISKKO API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: tighten to your Vercel URL in production
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(landing_router, prefix="/landing", tags=["landing"])


@app.get("/health")
def health():
    return {"status": "ok"}
