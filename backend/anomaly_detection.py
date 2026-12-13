
def detect_anomalies(trains):
    """
    Analyze train data and detect unusual delays.
    """

    anomalies = []

    for train in trains:
        delay = train["delay_minutes"]

        if delay >= 15:
            severity = "high"
            reason = "Significant train delay detected"

        elif delay >= 5:
            severity = "medium"
            reason = "Moderate train delay detected"

        else:
            continue

        anomalies.append({
            "train_id": train["train_id"],
            "departure_station": train["departure_station"],
            "arrival_station": train["arrival_station"],
            "delay_minutes": delay,
            "severity": severity,
            "reason": reason
        })

    return anomalies
