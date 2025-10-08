# Claim Process Service (Dockerized with Postgres)

## Overview
This FastAPI service processes dental claims, computes net fees, validates input, and stores results in Postgres.

## Run Locally with Docker
```bash
docker compose up --build
```

Access API docs: [http://localhost:8000/docs](http://localhost:8000/docs)

## Key Endpoints
- `POST /claims/`: Submit a claim JSON
- `GET /claims/top_providers`: Get top 10 provider NPIs by net fees

## CSV Input Example
You can easily convert your claim CSV to JSON before POSTing.
