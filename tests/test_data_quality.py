
from datetime import datetime, timezone

from backend.data_quality import (
    check_alert_completeness,
    check_data_freshness,
    generate_data_quality_report
)


def test_alert_completeness():
    alerts = [
        {"alert_id": "A1", "description": "Obras"},
        {"alert_id": "A2", "description": ""},
        {"alert_id": "", "description": "Retraso"}
    ]

    result = check_alert_completeness(alerts)

    assert result["total_alerts"] == 3
    assert result["complete_alerts"] == 1
    assert result["missing_id"] == 1
    assert result["missing_description"] == 1


def test_fresh_data():
    now = datetime.now(timezone.utc).isoformat()

    result = check_data_freshness(now)

    assert result["status"] == "FRESH"


def test_old_data():
    result = check_data_freshness(
        "2020-01-01T00:00:00+00:00"
    )

    assert result["status"] == "STALE"


def test_missing_timestamp():
    result = check_data_freshness(None)

    assert result["status"] == "UNKNOWN"


def test_data_quality_report():
    alerts = [
        {"alert_id": "A1", "description": "Obras"}
    ]

    now = datetime.now(timezone.utc).isoformat()

    result = generate_data_quality_report(
        alerts,
        now
    )

    assert result["data_source"] == "Renfe GTFS-Realtime"
    assert result["completeness"]["complete_alerts"] == 1
    assert result["freshness"]["status"] == "FRESH"
