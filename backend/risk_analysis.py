
def analyze_railway_risks(trains):
    """
    Analyze railway data and calculate risk levels.
    """

    risk_reports = []

    for train in trains:
        delay = train["delay_minutes"]

        if delay >= 30:
            risk_level = "critical"
            reason = "Very significant train delay"

        elif delay >= 15:
            risk_level = "high"
            reason = "Significant train delay"

        elif delay >= 5:
            risk_level = "medium"
            reason = "Moderate train delay"

        else:
            risk_level = "low"
            reason = "No significant delay detected"

        risk_reports.append({
            "train_id": train["train_id"],
            "departure_station": train["departure_station"],
            "arrival_station": train["arrival_station"],
            "delay_minutes": delay,
            "risk_level": risk_level,
            "reason": reason
        })

    return risk_reports
