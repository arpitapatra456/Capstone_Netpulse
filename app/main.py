from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import REPOSITORY_TYPE
from app.db.collections import ensure_indexes
from app.db.mongo import close_client, get_db
from app.repositories.device_repository import InMemoryDeviceRepository
from app.repositories.mongo_device_repository import MongoDeviceRepository
from app.routes import devices
from app.services.device_service import DeviceService


@asynccontextmanager
async def lifespan(app: FastAPI):
    if REPOSITORY_TYPE == "mongo":
        db = get_db()
        db.command("ping")
        ensure_indexes(db)
    yield
    close_client()


if REPOSITORY_TYPE == "mongo":
    repository = MongoDeviceRepository()
else:
    repository = InMemoryDeviceRepository()

service = DeviceService(repository)
devices.configure(service)

app = FastAPI(
    title="NetPulse Network Monitoring",
    description="REST API for network devices, status transitions, and offline alerts.",
    lifespan=lifespan,
)
app.include_router(devices.router)
