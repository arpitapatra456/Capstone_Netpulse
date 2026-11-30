from copy import deepcopy


class DeviceAlreadyExistsError(Exception):
    pass


class DeviceNotFoundError(Exception):
    pass


class InMemoryDeviceRepository:
    def __init__(self):
        self.devices = {}
        self.alerts = []

    def add_device(self, device):
        if device["device_id"] in self.devices:
            raise DeviceAlreadyExistsError(device["device_id"])
        self.devices[device["device_id"]] = deepcopy(device)
        return deepcopy(self.devices[device["device_id"]])

    def list_devices(self):
        return deepcopy(list(self.devices.values()))

    def get_device(self, device_id):
        device = self.devices.get(device_id)
        return deepcopy(device) if device is not None else None

    def update_status(self, device_id, status):
        device = self.devices.get(device_id)
        if device is None:
            return None
        device["status"] = status
        return deepcopy(device)

    def save_alert(self, alert):
        self.alerts.append(deepcopy(alert))
        return deepcopy(alert)

    def list_alerts(self):
        return deepcopy(self.alerts)
