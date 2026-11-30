from app.events import create_offline_alert
from app.repositories.device_repository import (
    DeviceAlreadyExistsError,
    DeviceNotFoundError,
)


class DeviceService:
    def __init__(self, repository):
        self.repository = repository

    def register(self, device):
        existing = self.repository.get_device(device["device_id"])
        if existing is not None:
            raise DeviceAlreadyExistsError(device["device_id"])
        return self.repository.add_device(device)

    def list(self):
        return self.repository.list_devices()

    def get(self, device_id):
        device = self.repository.get_device(device_id)
        if device is None:
            raise DeviceNotFoundError(device_id)
        return device

    def update_status(self, device_id, status):
        current = self.repository.get_device(device_id)
        if current is None:
            raise DeviceNotFoundError(device_id)

        previous_status = current.get("status", "online")
        updated = self.repository.update_status(device_id, status)
        if previous_status == "online" and status == "offline":
            create_offline_alert(self.repository, device_id)
        return updated

    def list_alerts(self):
        return self.repository.list_alerts()
