
import json
import logging

from config import LOG_FILE


# Configure security logging
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger("KernelGuard")


def collect_event(event):
    """Collect and store security events."""

    event_json = json.dumps(event)

    logger.info(event_json)

    print("[PROCESS EVENT DETECTED]")
    print(json.dumps(event, indent=4))
    print("-----------------------------------")
