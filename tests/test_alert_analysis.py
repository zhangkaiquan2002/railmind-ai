
from backend.alert_analysis import (
    classify_alert,
    assess_alert_impact,
    analyze_alert
)


def test_classify_works():
    result = classify_alert("Obras en la estación")
    assert result == "WORKS"


def test_classify_service_disruption():
    result = classify_alert("Circulación interrumpida")
    assert result == "SERVICE_DISRUPTION"


def test_classify_facility_issue():
    result = classify_alert("Ascensor fuera de servicio")
    assert result == "FACILITY_ISSUE"


def test_assess_high_impact():
    result = assess_alert_impact("SERVICE_DISRUPTION")
    assert result == "HIGH"


def test_analyze_alert():
    result = analyze_alert("Obras en la estación")

    assert result["category"] == "WORKS"
    assert result["impact"] == "MEDIUM"
