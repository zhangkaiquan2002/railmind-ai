import os
import requests
from backend.agent_tools import (
    get_railway_alerts,
    get_railway_cancellations
)


def detect_user_intent(question):
    """
    Identify the user's railway question type.
    """

    text = question.lower()

    if any(word in text for word in [
        "cancel",
        "canceled",
        "cancellation",
        "取消",
        "停运"
    ]):
        return "CANCELLATIONS"

    if any(word in text for word in [
        "alert",
        "alerts",
        "warning",
        "警报",
        "通知"
    ]):
        return "ALERTS"

    if any(word in text for word in [
        "risk",
        "incident",
        "problem",
        "风险",
        "事故",
        "问题"
    ]):
        return "RISK_ANALYSIS"

    if any(word in text for word in [
        "regulation",
        "rule",
        "reglamento",
        "法规",
        "规则"
    ]):
        return "REGULATIONS"

    return "GENERAL"

def run_agent(question):
    """
    Execute a railway task based on detected user intent.
    """

    intent = detect_user_intent(question)

    if intent == "ALERTS":

        alerts = get_railway_alerts()

        return {
            "intent": intent,
            "total": len(alerts),
            "results": alerts
        }

    elif intent == "CANCELLATIONS":

        cancellations = get_railway_cancellations()

        return {
            "intent": intent,
            "total": len(cancellations),
            "results": cancellations
        }

    elif intent == "REGULATIONS":

        rag_api_url = os.getenv(
            "RAG_API_URL",
            "http://127.0.0.1:8001"
        )

        response = requests.post(
            f"{rag_api_url}/search",
            json={
                "question": question,
                "top_k": 3
            },
            timeout=60
        )

        response.raise_for_status()

        data = response.json()

        return {
            "intent": intent,
            "total": data["total_results"],
            "results": data["results"]
        }

    elif intent == "RISK_ANALYSIS":

        alerts = get_railway_alerts()

        high_impact_alerts = [
            alert
            for alert in alerts
            if alert.get("impact") == "HIGH"
        ]

        return {
            "intent": intent,
            "total": len(high_impact_alerts),
            "results": high_impact_alerts
        }

    return {
        "intent": "GENERAL",
        "total": 0,
        "results": [],
        "message": "I could not identify a railway task."
    }