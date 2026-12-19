
import time
from datetime import datetime, timezone


# System monitoring metrics

REQUEST_COUNT = 0
ERROR_COUNT = 0
TOTAL_RESPONSE_TIME = 0.0


def record_request(response_time, is_error=False):
    """
    Record API request metrics.
    """

    global REQUEST_COUNT
    global ERROR_COUNT
    global TOTAL_RESPONSE_TIME

    REQUEST_COUNT += 1
    TOTAL_RESPONSE_TIME += response_time

    if is_error:
        ERROR_COUNT += 1


def get_system_metrics():
    """
    Return current system monitoring metrics.
    """

    average_response_time = 0.0
    error_rate = 0.0

    if REQUEST_COUNT > 0:
        average_response_time = (
            TOTAL_RESPONSE_TIME / REQUEST_COUNT
        )

        error_rate = (
            ERROR_COUNT / REQUEST_COUNT
        ) * 100

    return {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),

        "request_count": REQUEST_COUNT,

        "error_count": ERROR_COUNT,

        "error_rate_percent": round(
            error_rate, 2
        ),

        "average_response_time_ms": round(
            average_response_time * 1000,
            2
        )
    }