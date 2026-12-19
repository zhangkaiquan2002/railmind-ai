
from backend.renfe_data import (
    fetch_renfe_alerts,
    fetch_renfe_trip_updates
)

from backend.alert_analysis import analyze_alert


def get_railway_alerts():
    """
    Retrieve and analyze Renfe railway alerts.
    """

    data = fetch_renfe_alerts()

    analyzed_alerts = []

    for alert in data["alerts"]:

        analysis = analyze_alert(
            alert.get("description", "")
        )

        analyzed_alerts.append({
            **alert,
            **analysis
        })

    return analyzed_alerts


def get_railway_cancellations():
    """
    Retrieve canceled train trips.
    """

    data = fetch_renfe_trip_updates()

    return data["cancellations"]
