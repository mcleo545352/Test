# Calculator API (FastAPI)

Simple, modern FastAPI app that performs basic calculator operations.

Quickstart

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the app with uvicorn:

```bash
uvicorn app:app --reload --port 8000
```

3. Open the interactive docs at: http://127.0.0.1:8000/docs

Examples

- POST JSON:

```bash
curl -sS -X POST "http://127.0.0.1:8000/calculate" -H "Content-Type: application/json" -d '{"operation":"add","a":3,"b":4}'
```

- GET query:

```bash
curl "http://127.0.0.1:8000/calculate?operation=mul&a=3&b=4"
```

Notes

- Division by zero returns HTTP 400.
- Endpoints:
  - `GET /health` — simple health check
  - `POST /calculate` — JSON body
  - `GET /calculate` — query params
