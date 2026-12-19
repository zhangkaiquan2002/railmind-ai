
def classify_alert(description):
    """
    Classify Renfe railway alerts using keyword rules.
    """

    text = description.lower()

    # 1. Railway construction
    if any(word in text for word in [
        "obras",
        "trabajos",
        "construcción"
    ]):
        return "WORKS"

    # 2. Service interruption
    if any(word in text for word in [
        "interrumpida",
        "interrumpido",
        "suspendido",
        "sin servicio"
    ]):
        return "SERVICE_DISRUPTION"

    # 3. Replacement buses
    if any(word in text for word in [
        "autobús",
        "autobuses",
        "servicio alternativo por carretera"
    ]):
        return "REPLACEMENT_BUS"

    # 4. Train delays
    if any(word in text for word in [
        "demora",
        "retraso",
        "retrasos"
    ]):
        return "DELAY"

    # 5. Station facilities
    if any(word in text for word in [
        "ascensor",
        "asc ",
        "escalera mecánica",
        "fuera de servicio"
    ]):
        return "FACILITY_ISSUE"

    return "OTHER"

def assess_alert_impact(category):
    """
    Estimate operational impact based on alert category.
    This is a demonstration rule, not an official safety rating.
    """

    impact_levels = {
        "SERVICE_DISRUPTION": "HIGH",
        "WORKS": "MEDIUM",
        "REPLACEMENT_BUS": "MEDIUM",
        "DELAY": "MEDIUM",
        "FACILITY_ISSUE": "LOW",
        "OTHER": "LOW"
    }

    return impact_levels.get(category, "LOW")

def analyze_alert(description):
    """
    Analyze a railway alert and return its category and impact.
    """

    category = classify_alert(description)

    impact = assess_alert_impact(category)

    return {
        "description": description,
        "category": category,
        "impact": impact
    }
