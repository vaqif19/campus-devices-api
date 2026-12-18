from contextlib import asynccontextmanager
import logging
import time

from fastapi import FastAPI, Request

from database import init_db
from routers import devices

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("campus_devices_api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    logger.info("SQLite verilənlər bazası hazırdır (campus_devices.db)")
    yield


app = FastAPI(
    title="Campus Network Devices API",
    description="Universitet şəbəkə avadanlıqlarını (kamera, access point, switch) izləmək üçün REST API",
    version="1.0.0",
    lifespan=lifespan,
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start_time) * 1000
    logger.info(
        "%s %s -> %d (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
    return response


app.include_router(devices.router)
