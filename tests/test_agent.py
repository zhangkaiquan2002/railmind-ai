
from backend.agent import detect_user_intent, run_agent


def test_detect_alerts():
    assert detect_user_intent("Show railway alerts") == "ALERTS"


def test_detect_cancellations():
    assert detect_user_intent("Show train cancellations") == "CANCELLATIONS"


def test_detect_risk_analysis():
    assert detect_user_intent("Analyze railway risks") == "RISK_ANALYSIS"


def test_detect_regulations():
    assert detect_user_intent("查询铁路法规") == "REGULATIONS"


def test_detect_general():
    assert detect_user_intent("Hello") == "GENERAL"

from unittest.mock import patch


def test_run_agent_alerts():
    fake_alerts = [
        {
            "alert_id": "TEST_001",
            "description": "Obras en la estación",
            "category": "WORKS",
            "impact": "MEDIUM"
        }
    ]

    with patch(
        "backend.agent.get_railway_alerts",
        return_value=fake_alerts
    ):
        from backend.agent import run_agent

        result = run_agent("Show railway alerts")

    assert result["intent"] == "ALERTS"
    assert result["total"] == 1
    assert len(result["results"]) == 1
    assert result["results"][0]["alert_id"] == "TEST_001"

def test_run_agent_cancellations():
    fake_cancellations = [
        {
            "update_id": "TEST_CANCEL_001",
            "trip_id": "TRIP_001",
            "status": "CANCELED"
        }
    ]

    with patch(
        "backend.agent.get_railway_cancellations",
        return_value=fake_cancellations
    ):
        result = run_agent("Show train cancellations")

    assert result["intent"] == "CANCELLATIONS"
    assert result["total"] == 1
    assert len(result["results"]) == 1
    assert result["results"][0]["status"] == "CANCELED"

def test_run_agent_regulations():
    fake_response = {
        "total_results": 1,
        "results": [
            {
                "text": "Railway circulation regulation",
                "source": "railway_circulation_regulation.pdf",
                "page": 15,
                "distance": 0.2
            }
        ]
    }

    with patch("backend.agent.requests.post") as mock_post:
        mock_post.return_value.json.return_value = fake_response
        mock_post.return_value.raise_for_status.return_value = None

        result = run_agent("查询铁路法规")

    assert result["intent"] == "REGULATIONS"
    assert result["total"] == 1
    assert result["results"][0]["page"] == 15

def test_run_agent_risk_analysis():
    fake_alerts = [
        {
            "alert_id": "TEST_HIGH_001",
            "description": "Circulación interrumpida",
            "impact": "HIGH"
        },
        {
            "alert_id": "TEST_LOW_001",
            "description": "Ascensor fuera de servicio",
            "impact": "LOW"
        }
    ]

    with patch(
        "backend.agent.get_railway_alerts",
        return_value=fake_alerts
    ):
        result = run_agent("Analyze railway risks")

    assert result["intent"] == "RISK_ANALYSIS"
    assert result["total"] == 1
    assert result["results"][0]["alert_id"] == "TEST_HIGH_001"
    assert result["results"][0]["impact"] == "HIGH"
