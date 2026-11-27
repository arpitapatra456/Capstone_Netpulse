# NetPulse

A small, in-memory FastAPI device-monitoring API. It records one alert when a
registered device transitions from online to offline; it does not contact real
devices or persist data across restarts.

## Run

From the project root, install `requirements.txt` in your selected Python
environment, then start the API:

```bash
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to try the six
endpoints. Run the tests with `python -m pytest -q`.

## Architecture

- **Routes** define the HTTP contract and translate service errors to HTTP
  responses.
- **Service** applies device business rules and detects online-to-offline
  transitions.
- **Repository** owns the in-memory device dictionary and alert list. A future
  repository implementation could replace it without changing service rules.
- **Events** create and record the offline-transition alert.

These modules run together as one deployable modular monolith.
