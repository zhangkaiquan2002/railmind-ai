# RailMind AI — System Architecture

## 1. Project Overview

RailMind AI is an educational railway monitoring and decision-support prototype designed to collect railway service information, analyze alerts, retrieve railway regulations, and monitor system performance.

The application follows a three-service architecture using Docker Compose.

## 2. System Architecture

```text
                    USER / OPERATOR
                           |
                           v
                  REACT + VITE FRONTEND
                           |
                       REST API
                           |
                           v
                    FASTAPI BACKEND
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
    RENFE DATA       AI AGENT         MONITORING
    INTEGRATION      & TOOLS          & ANALYTICS
          |                |                |
          v                v                v
    ALERT ANALYSIS   RISK ANALYSIS    DATA QUALITY
          |
          v
       RAG SERVICE
          |
          v
       CHROMADB
          |
          v
   RAILWAY REGULATION PDF


EXTERNAL DATA SOURCE:
RENFE GTFS-REALTIME
- Alerts
- Trip Updates
```

## 3. Frontend Layer

Technology: React and Vite.

Responsibilities:

- Display railway dashboard information.
- Visualize train locations on a map.
- Display railway alerts and cancellations.
- Show alert statistics and data quality.
- Display system monitoring metrics.
- Provide an interface for railway questions.

Main files:

- `frontend/src/App.jsx`
- `frontend/src/RailwayMap.jsx`
- `frontend/src/App.css`

## 4. Backend Layer

Technology: Python and FastAPI.

Responsibilities:

- Provide REST API endpoints.
- Retrieve Renfe railway data.
- Analyze railway alerts.
- Identify canceled train trips.
- Perform demonstration risk analysis.
- Coordinate AI Agent tools.
- Generate system monitoring metrics.

Main modules:

- `backend/main.py`
- `backend/renfe_data.py`
- `backend/alert_analysis.py`
- `backend/alert_analytics.py`
- `backend/data_quality.py`
- `backend/agent.py`
- `backend/agent_tools.py`
- `backend/monitoring.py`

## 5. RAG Knowledge Layer

Technology:

- ChromaDB
- Sentence Transformers
- multilingual-e5-small
- pypdf

Workflow:

1. Load railway regulation PDF documents.
2. Extract text from PDF pages.
3. Split text into smaller chunks.
4. Generate multilingual embeddings.
5. Store embeddings and metadata in ChromaDB.
6. Convert user questions into query embeddings.
7. Retrieve relevant document sections.
8. Return text excerpts and source page information.

Main modules:

- `backend/document_loader.py`
- `backend/text_splitter.py`
- `backend/vector_database.py`
- `backend/rag_search.py`
- `backend/rag_api.py`
- `backend/ai_assistant.py`

## 6. AI Agent Layer

The current Agent uses rule-based intent detection.

Supported intents:

- ALERTS
- CANCELLATIONS
- RISK_ANALYSIS
- REGULATIONS
- GENERAL

The Agent selects backend tools according to the detected intent and returns structured results.

## 7. Data Integration

External data source:

Renfe GTFS-Realtime.

Integrated feeds:

- `alerts.json`
- `trip_updates_LD.json`

The application processes service alerts and canceled trip updates.

Data availability and completeness depend on the external provider.

## 8. Monitoring Layer

The monitoring module records:

- API request count.
- API error count.
- Error rate.
- Average response time.

The data quality module checks:

- Missing alert IDs.
- Missing descriptions.
- Data retrieval freshness.

## 9. Deployment Architecture

Docker Compose runs three services:

| Service | Port | Responsibility |
|---|---:|---|
| Frontend | 5173 | Web dashboard |
| Backend | 8000 | Main REST API |
| RAG | 8001 | Document retrieval |

The services communicate through the Docker Compose network.

## 10. Safety and Limitations

RailMind AI is an educational prototype.

- Train positions displayed on the demonstration map are simulated.
- Alert categories and impact levels use demonstration keyword rules.
- RAG results are document excerpts, not verified operational instructions.
- Monitoring metrics are stored in process memory.
- External railway data may be delayed, incomplete, or unavailable.

The system must not control trains, railway signals, switches, or real railway operations.

Human verification and official railway procedures remain essential.

## 11. Future Improvements

- Improve alert classification.
- Add more railway data sources.
- Improve multilingual question answering.
- Introduce persistent monitoring storage.
- Add more integration tests.
- Prepare production deployment configuration.
