from pymongo import ASCENDING, DESCENDING


def device_document(payload):
    document = dict(payload)
    document.setdefault("location", None)
    return document


def deserialize_device(document):
    if document is None:
        return None
    result = dict(document)
    result.pop("_id", None)
    result.setdefault("location", None)
    return result


def deserialize_alert(document):
    if document is None:
        return None
    result = dict(document)
    result.pop("_id", None)
    return result


def ensure_indexes(db):
    db.devices.create_index([("device_id", ASCENDING)], unique=True, name="device_id_1")
    db.alerts.create_index([("device_id", ASCENDING)], name="alert_device_id_1")
    db.alerts.create_index([("timestamp", DESCENDING)], name="alert_timestamp_-1")
