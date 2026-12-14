from fastapi import FastAPI

app = FastAPI(
    title="Cortex AI",
    description="AI-powered Knowledge Base",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Cortex AI",
        "status": "running",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
