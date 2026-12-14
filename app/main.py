
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from app.core.database import Database


@asynccontextmanager
async def lifespan(app: FastAPI):

    await Database.connect()

    app.state.db = Database.db

    try:
        yield
    finally:
        await Database.close()


app = FastAPI(
    title="Cortex AI",
    description="AI-powered Knowledge Base",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Cortex AI",
        "status": "running"
    }


@app.get("/health")
async def health(request: Request):

    await request.app.state.db.command("ping")

    return {
        "status": "healthy",
        "database": "connected"
    }
