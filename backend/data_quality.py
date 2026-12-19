

def check_alert_completeness(alerts):
    """
    Check whether railway alerts contain required fields.
    """

    total_alerts = len(alerts)

    missing_id = 0
    missing_description = 0
    complete_alerts = 0

    for alert in alerts:

        has_id = bool(alert.get("alert_id"))

        has_description = bool(
            alert.get("description", "").strip()
        )

        if not has_id:
            missing_id += 1

        if not has_description:
            missing_description += 1

        if has_id and has_description:
            complete_alerts += 1

    return {
        "total_alerts": total_alerts,
        "missing_id": missing_id,
        "missing_description": missing_description,
        "complete_alerts": complete_alerts
    }

from datetime import datetime, timezone


def check_data_freshness(fetched_at, max_age_seconds=300):
    """
    Check whether railway data is fresh.
    Default maximum age: 5 minutes.
    """

    if not fetched_at:
        return {
            "status": "UNKNOWN",
            "age_seconds": None
        }

    try:
        fetch_time = datetime.fromisoformat(
            fetched_at.replace("Z", "+00:00")
        )

        if fetch_time.tzinfo is None:
            fetch_time = fetch_time.replace(
                tzinfo=timezone.utc
            )

        current_time = datetime.now(timezone.utc)

        age_seconds = (
            current_time - fetch_time
        ).total_seconds()

        if age_seconds < 0:
            return {
                "status": "INVALID_TIMESTAMP",
                "age_seconds": age_seconds
            }

        status = (
            "FRESH"
            if age_seconds <= max_age_seconds
            else "STALE"
        )

        return {
            "status": status,
            "age_seconds": round(age_seconds, 2)
        }

    except (ValueError, TypeError):
        return {
            "status": "INVALID_TIMESTAMP",
            "age_seconds": None
        }

def generate_data_quality_report(alerts, fetched_at):
    """
    Generate a railway data quality report.
    """

    completeness = check_alert_completeness(alerts)

    freshness = check_data_freshness(fetched_at)

    return {
        "data_source": "Renfe GTFS-Realtime",
        "completeness": completeness,
        "freshness": freshness
    }
