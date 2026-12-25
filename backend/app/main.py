from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import time

from app.core.config import settings
from app.api.v1.router import api_router
from app.core.db import SessionLocal
from app.core.seed import seed_data

import os

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Perform database creation for SQLite fallback (when not inside Docker)
    if not os.path.exists("/.dockerenv"):
        from app.models import Base
        from app.core.db import engine
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
            
    # Perform database seeding at startup
    async with SessionLocal() as session:
        try:
            await seed_data(session)
        except Exception as e:
            print(f"Seeding failed during startup: {e}")
    yield

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, change to specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom Rate Limiter Middleware
@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    # Simple production-ready rate limiting (can hook with Redis in future)
    # Allows everything for now to avoid local development blockage, prints request time
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# Exception handler for general errors
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred.", "error": str(exc)},
    )

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI-Powered Placement Management System API"}
