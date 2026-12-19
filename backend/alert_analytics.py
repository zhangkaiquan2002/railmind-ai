
def count_alert_categories(alerts):
    """
    Count railway alerts by category.
    """

    category_counts = {}

    for alert in alerts:
        category = alert.get("category", "OTHER")

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    return category_counts

def count_alert_impacts(alerts):
    """
    Count railway alerts by impact level.
    """

    impact_counts = {}

    for alert in alerts:
        impact = alert.get("impact", "LOW")

        impact_counts[impact] = (
            impact_counts.get(impact, 0) + 1
        )

    return impact_counts

def count_total_alerts(alerts):
    """
    Return the total number of railway alerts.
    """

    return len(alerts)

def generate_alert_analytics(alerts):
    """
    Generate a complete railway alert analytics report.
    """

    return {
        "total_alerts": count_total_alerts(alerts),
        "category_statistics": count_alert_categories(alerts),
        "impact_statistics": count_alert_impacts(alerts)
    }
