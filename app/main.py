from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.core.lifespan import lifespan
from app.core.config import settings
from app.api.routes import api_router

# Create FastAPI application with lifespan management
app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.PROJECT_DESCRIPTION,
    version=settings.PROJECT_VERSION,
    lifespan=lifespan
)

# Mount static files and API routes
app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(api_router)

# Direct execution support
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=settings.DEBUG)