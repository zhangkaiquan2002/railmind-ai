from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from backend.data import trains
from backend.anomaly_detection import detect_anomalies
from backend.risk_analysis import analyze_railway_risks
from backend.renfe_data import (
    fetch_renfe_alerts,
    fetch_renfe_trip_updates
)
from backend.alert_analysis import analyze_alert
from backend.alert_analytics import generate_alert_analytics
from backend.data_quality import generate_data_quality_report
from backend.agent import run_agent
import requests
import os
import time

from backend.monitoring import (
    record_request,
    get_system_metrics
)
RAG_API_URL = os.getenv(
    "RAG_API_URL",
    "http://127.0.0.1:8001"
)
app = FastAPI(
    title="RailMind AI",
    description="Intelligent Railway Monitoring System",
    version="1.0.0"
)

@app.middleware("http")
async def monitor_requests(request, call_next):
    start_time = time.perf_counter()

    is_error = False

    try:
        response = await call_next(request)

        if response.status_code >= 400:
            is_error = True

        return response

    except Exception:
        is_error = True
        raise

    finally:
        response_time = time.perf_counter() - start_time

        record_request(
            response_time,
            is_error=is_error
        )

class KnowledgeSearchRequest(BaseModel):
    question: str
    top_k: int = 3

class KnowledgeAskRequest(BaseModel):
    question: str
class AgentAskRequest(BaseModel):
    question: str    
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to RailMind AI",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "RailMind AI",
        "version": "1.0.0"
    }

@app.get("/monitoring")
def get_monitoring_metrics():
    return get_system_metrics()

@app.get("/renfe/alerts")
def get_renfe_alerts():
    try:
        data = fetch_renfe_alerts()

        data["alerts"] = [
            {
                **alert,
                **analyze_alert(alert.get("description", ""))
            }
            for alert in data["alerts"]
        ]

        return data

    except requests.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Renfe data service error: {error}"
        )

    except (ValueError, KeyError) as error:
        raise HTTPException(
            status_code=502,
            detail=f"Invalid Renfe data: {error}"
        )

@app.get("/renfe/analytics")
def get_renfe_analytics():
    try:
        data = fetch_renfe_alerts()

        analyzed_alerts = [
            {
                **alert,
                **analyze_alert(alert.get("description", ""))
            }
            for alert in data["alerts"]
        ]

        return generate_alert_analytics(analyzed_alerts)

    except requests.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Renfe data service error: {error}"
        )

@app.get("/renfe/data-quality")
def get_renfe_data_quality():
    try:
        data = fetch_renfe_alerts()

        report = generate_data_quality_report(
            data["alerts"],
            data["fetched_at"]
        )

        return report

    except requests.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Renfe data service error: {error}"
        )

    except (ValueError, KeyError) as error:
        raise HTTPException(
            status_code=502,
            detail=f"Invalid Renfe data: {error}"
        )

    except (ValueError, KeyError) as error:
        raise HTTPException(
            status_code=502,
            detail=f"Invalid Renfe data: {error}"
        )

@app.get("/renfe/trip-updates")
def get_renfe_trip_updates():
    try:
        return fetch_renfe_trip_updates()

    except requests.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Renfe data service error: {error}"
        )

    except (ValueError, KeyError) as error:
        raise HTTPException(
            status_code=502,
            detail=f"Invalid Renfe data: {error}"
        )
@app.get("/trains")
def get_trains():
    return {
        "total": len(trains),
        "trains": trains
    }

@app.get("/trains/{train_id}")
def get_train(train_id: str):
    for train in trains:
        if train["train_id"] == train_id:
            return train

    raise HTTPException(
        status_code=404,
        detail="Train not found"
    )

@app.get("/alerts")
def get_alerts():
    alerts = []

    for train in trains:
        delay = train["delay_minutes"]

        if delay > 0:
            if delay >= 15:
                severity = "high"
            else:
                severity = "low"

            alerts.append({
                "train_id": train["train_id"],
                "departure_station": train["departure_station"],
                "arrival_station": train["arrival_station"],
                "delay_minutes": delay,
                "severity": severity,
                "message": f"Train {train['train_id']} is delayed by {delay} minutes."
            })

    return {
        "total_alerts": len(alerts),
        "alerts": alerts
    }

@app.get("/statistics")
def get_statistics():
    total_trains = len(trains)

    delayed_trains = [
        train for train in trains
        if train["delay_minutes"] > 0
    ]

    on_time_trains = [
        train for train in trains
        if train["delay_minutes"] == 0
    ]

    total_delay = sum(
        train["delay_minutes"]
        for train in delayed_trains
    )

    average_delay = (
        total_delay / len(delayed_trains)
        if delayed_trains else 0
    )

    high_alerts = sum(
        1 for train in delayed_trains
        if train["delay_minutes"] >= 15
    )

    return {
        "total_trains": total_trains,
        "on_time_trains": len(on_time_trains),
        "delayed_trains": len(delayed_trains),
        "average_delay_minutes": round(average_delay, 2),
        "high_alerts": high_alerts
    }


@app.get("/anomalies")
def get_anomalies():
    anomalies = detect_anomalies(trains)

    return {
        "total_anomalies": len(anomalies),
        "anomalies": anomalies
    }

@app.get("/risk-analysis")
def get_risk_analysis():
    risk_reports = analyze_railway_risks(trains)

    return {
        "total_reports": len(risk_reports),
        "risk_reports": risk_reports
    }
@app.get("/knowledge/status")
def get_knowledge_status():
    return {
        "status": "RAG database ready",
        "database": "ChromaDB",
        "collection": "railway_regulations",
        "total_documents": 781
    }


@app.post("/knowledge/search")
def search_knowledge(request: KnowledgeSearchRequest):
    question = request.question
    top_k = request.top_k
    try:
        response = requests.post(
          f"{RAG_API_URL}/search",
            json={
                "question": question,
                "top_k": top_k
            },
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=503,
            detail="RAG service is unavailable. Please check whether port 8001 is running."
        )

@app.post("/knowledge/ask")
def ask_knowledge(request: KnowledgeAskRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        response = requests.post(
            f"{RAG_API_URL}/ask",
            json={
                "question": request.question
            },
            timeout=90
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError as error:
        raise HTTPException(
            status_code=error.response.status_code,
            detail=error.response.json().get(
                "detail",
                "AI assistant request failed."
            )
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503,
            detail="AI assistant service is unavailable. Please check whether port 8001 is running."
        )
@app.post("/agent/ask")
def ask_agent(request: AgentAskRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        result = run_agent(request.question)

        return {
            "question": request.question,
            "intent": result["intent"],
            "total": result["total"],
            "results": result.get("results", []),
            "message": result.get("message")
        }

    except requests.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Agent service error: {error}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Agent execution error: {error}"
        )