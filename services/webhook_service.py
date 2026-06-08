"""Webhook notification service."""
import logging

import requests

logger = logging.getLogger(__name__)


def send_webhook(url: str, payload: dict) -> bool:
    """Send a webhook notification.

    Args:
        url: Webhook URL to send the notification to.
        payload: JSON payload to send.

    Returns:
        True if the webhook was sent successfully, False otherwise.
    """
    try:
        response = requests.post(
            url,
            json=payload,
            headers={'Content-Type': 'application/json'},
            timeout=10,
        )
        if 200 <= response.status_code < 300:
            return True
        logger.warning(
            "Webhook returned status %d: %s",
            response.status_code,
            response.text,
        )
        return False
    except requests.RequestException as exc:
        logger.error("Webhook request failed: %s", exc)
        return False