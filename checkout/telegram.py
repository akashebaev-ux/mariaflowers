"""
Telegram alerts for the shop.

When an order is paid, the shop's Telegram chats get a message with the
full order details. Telegram bots are free: create one with @BotFather
and set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_IDS.
"""

import logging

import requests
from django.conf import settings
from django.utils import timezone

from .models import Order
from .whatsapp import build_paid_order_message


logger = logging.getLogger(__name__)

TELEGRAM_API_URL = "https://api.telegram.org/bot{token}/{method}"
# Telegram rejects messages longer than this.
MAX_MESSAGE_LENGTH = 4096


def telegram_is_configured():
    """Return True if a bot token and at least one chat id are set."""

    return bool(
        settings.TELEGRAM_BOT_TOKEN
        and settings.TELEGRAM_CHAT_IDS
    )


def call_telegram(method, payload=None):
    """Call a Telegram Bot API method and return its JSON response."""

    response = requests.post(
        TELEGRAM_API_URL.format(
            token=settings.TELEGRAM_BOT_TOKEN,
            method=method,
        ),
        json=payload or {},
        timeout=15,
    )
    response.raise_for_status()

    return response.json()


def send_telegram_message(text):
    """
    Send a plain-text message to every configured chat.

    Return True if it reached at least one chat. Errors are logged,
    never raised, so a Telegram problem cannot break checkout.
    """

    if not telegram_is_configured():
        logger.info("Telegram alerts are not configured.")
        return False

    if len(text) > MAX_MESSAGE_LENGTH:
        text = text[:MAX_MESSAGE_LENGTH - 1] + "…"

    delivered = False

    for chat_id in settings.TELEGRAM_CHAT_IDS:
        try:
            call_telegram(
                "sendMessage",
                {
                    "chat_id": chat_id,
                    "text": text,
                    "disable_web_page_preview": True,
                },
            )
            delivered = True

        except (requests.RequestException, ValueError) as error:
            # Never log the full URL: it contains the bot token.
            response = getattr(error, "response", None)
            logger.error(
                "Telegram message to chat %s failed: %s",
                chat_id,
                response.text[:500] if response is not None
                else type(error).__name__,
            )

    return delivered


def send_paid_order_telegram(order):
    """
    Alert the shop on Telegram about a paid order, once per order.

    Return True if the alert was sent by this call.
    """

    if not order.is_paid or not telegram_is_configured():
        return False

    # Claim the order first, so a repeated Stripe notice arriving at
    # the same time cannot send a second alert.
    claimed = Order.objects.filter(
        pk=order.pk,
        telegram_sent_at__isnull=True,
    ).update(telegram_sent_at=timezone.now())

    if not claimed:
        return False

    if send_telegram_message(build_paid_order_message(order)):
        return True

    # Sending failed: release the claim so a later retry can try again.
    Order.objects.filter(pk=order.pk).update(telegram_sent_at=None)

    return False
