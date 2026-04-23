from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.analyze import router as analyze_router
from app.api.upload import router as upload_router
from app.core.config import get_settings
from app.core.logging_config import setup_logging
from app.db.base import Base
from app.db.session import engine

setup_logging()
settings = get_settings()

app = FastAPI(title=settings.app_name, debug=settings.debug)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.exception_handler(Exception)
async def unhandled_exception_handler(_: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": f"Unexpected server error: {str(exc)}"})


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(upload_router)
app.include_router(analyze_router)
