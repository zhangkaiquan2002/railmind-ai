
import requests
from datetime import datetime, timezone


# Renfe official GTFS-Realtime JSON feeds

ALERTS_URL = "https://gtfsrt.renfe.com/alerts.json"

TRIP_UPDATES_URL = (
    "https://gtfsrt.renfe.com/trip_updates_LD.json"
)


def get_current_time():
    """Return current UTC time."""
    return datetime.now(timezone.utc).isoformat()


def fetch_feed(url):
    """Download and validate a Renfe JSON feed."""

    response = requests.get(url, timeout=20)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, dict):
        raise ValueError("Invalid Renfe feed format.")

    header = data.get("header", {})
    entities = data.get("entity", [])

    if not isinstance(entities, list):
        raise ValueError("Invalid entity list.")

    timestamp = header.get("timestamp")

    feed_time = None

    if timestamp:
        feed_time = datetime.fromtimestamp(
            int(timestamp),
            tz=timezone.utc
        ).isoformat()

    return {
        "source": "Renfe GTFS-Realtime",
        "source_url": url,
        "fetched_at": get_current_time(),
        "feed_timestamp": feed_time,
        "entity_count": len(entities),
        "entities": entities
    }


def fetch_renfe_alerts():
    """Fetch and extract Renfe service alerts."""

    feed = fetch_feed(ALERTS_URL)

    alerts = []

    for entity in feed["entities"]:

        alert = entity.get("alert", {})

        translations = (
            alert
            .get("descriptionText", {})
            .get("translation", [])
        )

        spanish_text = next(
            (
                item.get("text", "")
                for item in translations
                if item.get("language") == "es"
            ),
            ""
        )

        if not spanish_text and translations:
            spanish_text = translations[0].get("text", "")

        informed_entities = alert.get(
            "informedEntity", []
        )

        alerts.append({
            "alert_id": entity.get("id"),
            "description": spanish_text,
            "routes": [
                item.get("routeId")
                for item in informed_entities
                if item.get("routeId")
            ],
            "active_period": alert.get("activePeriod", [])
        })

    feed["alerts"] = alerts
    del feed["entities"]

    return feed


def fetch_renfe_trip_updates():
    """Fetch Renfe trip updates and identify cancellations."""

    feed = fetch_feed(TRIP_UPDATES_URL)

    cancellations = []

    for entity in feed["entities"]:

        trip_update = entity.get("tripUpdate", {})
        trip = trip_update.get("trip", {})

        if trip.get("scheduleRelationship") == "CANCELED":

            cancellations.append({
                "update_id": entity.get("id"),
                "trip_id": trip.get("tripId"),
                "status": "CANCELED"
            })

    feed["cancellations"] = cancellations
    del feed["entities"]

    return feed


if __name__ == "__main__":

    print("Testing Renfe official data feeds...")

    try:
        alerts = fetch_renfe_alerts()

        print("\nRenfe alerts:")
        print("Total:", alerts["entity_count"])
        print("Fetched at:", alerts["fetched_at"])

        for item in alerts["alerts"][:3]:
            print("\nAlert ID:", item["alert_id"])
            print("Description:", item["description"][:200])

        updates = fetch_renfe_trip_updates()

        print("\nRenfe trip updates:")
        print("Total:", updates["entity_count"])
        print(
            "Canceled trips:",
            len(updates["cancellations"])
        )

    except Exception as error:
        print("Renfe data error:", error)
