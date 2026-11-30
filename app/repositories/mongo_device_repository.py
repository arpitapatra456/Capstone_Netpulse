from pymongo.errors import DuplicateKeyError

from app.config import ALERTS_COLLECTION, DEVICES_COLLECTION
from app.db.collections import deserialize_alert, deserialize_device, device_document
from app.db.mongo import get_db
from app.repositories.device_repository import (
    DeviceAlreadyExistsError,
)


class MongoDeviceRepository:
    def __init__(self, db=None):
        self.db = db or get_db()
        self.devices = self.db[DEVICES_COLLECTION]
        self.alerts = self.db[ALERTS_COLLECTION]

    def add_device(self, device):
        try:
            document = device_document(device)
            self.devices.insert_one(document)
            return deserialize_device(document)
        except DuplicateKeyError as exc:
            raise DeviceAlreadyExistsError(device["device_id"]) from exc

    def list_devices(self):
        return [deserialize_device(document) for document in self.devices.find()]

    def get_device(self, device_id):
        return deserialize_device(self.devices.find_one({"device_id": device_id}))

    def update_status(self, device_id, status):
        document = self.devices.find_one_and_update(
            {"device_id": device_id},
            {"$set": {"status": status}},
            return_document=True,
        )
        return deserialize_device(document)

    def save_alert(self, alert):
        document = dict(alert)
        self.alerts.insert_one(document)
        return deserialize_alert(document)

    def list_alerts(self):
        return [deserialize_alert(document) for document in self.alerts.find().sort("timestamp", 1)]
