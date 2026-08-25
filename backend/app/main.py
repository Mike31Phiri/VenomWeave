from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api import auth
from app.api import repositories
from app.api import pipelines
from app.api import scans
from app.api import webhooks
from app.api import dashboard
from app.database.connection import engine
from app.models.base import Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="VenomWeave API",
    description="Backend API for CI/CD Pipeline Poisoning Detection",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(repositories.router)
app.include_router(pipelines.router)
app.include_router(scans.router)
app.include_router(webhooks.router)
app.include_router(dashboard.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
