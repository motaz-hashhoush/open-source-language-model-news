from fastapi import FastAPI
from api.routes import analysis_router
from core.config import settings
import uvicorn

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

app.include_router(analysis_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "healthy", "categories": settings.VALID_CATEGORIES}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
