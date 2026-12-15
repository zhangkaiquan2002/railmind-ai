from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.data import trains
from backend.anomaly_detection import detect_anomalies
from backend.risk_analysis import analyze_railway_risks
app = FastAPI(
    title="RailMind AI",
    description="Intelligent Railway Monitoring System",
    version="1.0.0"
)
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