# RailMind AI — API Documentation

## 1. Overview

RailMind AI provides REST API services through FastAPI.

The main backend API runs at:

`http://localhost:8000`

The RAG service runs at:

`http://localhost:8001`

Interactive API documentation is available at:

- Backend: http://localhost:8000/docs
- RAG: http://localhost:8001/docs

## 2. Backend API Endpoints

### General Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Main API information |
| GET | `/health` | Check backend health |
| GET | `/trains` | Retrieve train information |
| GET | `/trains/{train_id}` | Retrieve a specific train |
| GET | `/statistics` | Retrieve train statistics |
| GET | `/alerts` | Retrieve railway alerts |
| GET | `/anomalies` | Retrieve detected anomalies |
| GET | `/risk-analysis` | Retrieve demonstration risk analysis |

### Renfe Data Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/renfe/alerts` | Retrieve and analyze Renfe alerts |
| GET | `/renfe/trip-updates` | Retrieve trip updates and cancellations |
| GET | `/renfe/analytics` | Generate alert statistics |
| GET | `/renfe/data-quality` | Generate data quality report |

### Knowledge Center Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/knowledge/status` | Check knowledge service status |
| POST | `/knowledge/search` | Search railway regulation documents |
| POST | `/knowledge/ask` | Retrieve relevant information for a railway question |

### AI Agent Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/agent/ask` | Submit a question to the railway AI Agent |

### Monitoring Endpoint

| Method | Endpoint | Description |
|---|---|---|
| GET | `/monitoring` | Retrieve API monitoring metrics |

## 3. RAG API

Base URL:

`http://localhost:8001`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check RAG service health |
| POST | `/search` | Search railway regulation documents |
| POST | `/ask` | Retrieve information for a railway question |

## 4. Example Requests

### Check Backend Health

```bash
curl http://localhost:8000/health
```

### Retrieve Renfe Alerts

```bash
curl http://localhost:8000/renfe/alerts
```

### Retrieve System Monitoring Metrics

```bash
curl http://localhost:8000/monitoring
```

### Search Railway Regulations

```bash
curl -X POST http://localhost:8001/search \
-H "Content-Type: application/json" \
-d '{"question":"¿Qué es el Reglamento de Circulación Ferroviaria?","top_k":3}'
```

### Ask the AI Agent

```bash
curl -X POST http://localhost:8000/agent/ask \
-H "Content-Type: application/json" \
-d '{"question":"Show railway alerts"}'
```

## 5. Input Validation

The RAG search endpoint validates user input.

Examples of validation rules:

- Empty questions are rejected.
- The `top_k` parameter must be between 1 and 10.

Invalid requests return appropriate HTTP error responses.

## 6. HTTP