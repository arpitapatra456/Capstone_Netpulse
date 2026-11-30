# NetPulse

FastAPI network-monitoring capstone with a swappable repository layer and MongoDB persistence.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Ensure MongoDB is reachable at `MONGODB_URI`. To use isolated in-memory storage, set `REPOSITORY_TYPE=inmemory` in `.env`.

## Run

```bash
python -m uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` and `http://127.0.0.1:8000/openapi.json`.

## Test

```bash
python -m pytest -q
```

## MongoDB verification

```bash
python -c "from app.db.mongo import get_db; from app.db.collections import ensure_indexes; db=get_db(); ensure_indexes(db); print(db.list_collection_names()); print(db.devices.index_information())"
```

The `device_id_1` index must have `unique: true`. Devices and alerts persist across server restarts when `REPOSITORY_TYPE=mongo`.
