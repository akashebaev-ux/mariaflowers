"""
Help set up Telegram order alerts.

    python manage.py telegram_setup          # list chats that wrote to the bot
    python manage.py telegram_setup --test   # send a test alert
"""

import requests
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from checkout.telegram import (
    call_telegram,
    send_telegram_message,
    telegram_is_configured,
)


class Command(BaseCommand):
    help = (
        "List the Telegram chats that have messaged the shop's bot "
        "(to find TELEGRAM_CHAT_IDS), or send a test alert with --test."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--test",
            action="store_true",
            help="Send a test message to TELEGRAM_CHAT_IDS.",
        )

    def handle(self, *args, **options):
        if not settings.TELEGRAM_BOT_TOKEN:
            raise CommandError(
                "TELEGRAM_BOT_TOKEN is not set. Create a bot with "
                "@BotFather in Telegram and set the token first."
            )

        if options["test"]:
            self._send_test()
        else:
            self._list_chats()

    def _send_test(self):
        if not telegram_is_configured():
            raise CommandError(
                "TELEGRAM_CHAT_IDS is not set. Run this command without "
                "--test to find the chat id."
            )

        if send_telegram_message(
            "🌸 MariaFlowers: Telegram order alerts are working."
        ):
            self.stdout.write(self.style.SUCCESS("Test message sent."))
        else:
            raise CommandError(
                "The test message could not be sent. Check the token, "
                "the chat ids, and that the bot was added to the chat."
            )

    def _list_chats(self):
        try:
            bot = call_telegram("getMe")["result"]
            updates = call_telegram("getUpdates")["result"]
        except (requests.RequestException, KeyError, ValueError):
            raise CommandError(
                "Telegram did not accept the bot token. "
                "Check TELEGRAM_BOT_TOKEN."
            )

        self.stdout.write(f"Bot: @{bot.get('username')}")

        chats = {}
        for update in updates:
            for key in ("message", "channel_post", "my_chat_member"):
                chat = (update.get(key) or {}).get("chat")
                if chat:
                    chats[chat["id"]] = chat

        if not chats:
            self.stdout.write(
                "No chats found yet. Send any message to the bot (or add "
                "it to a group and write there), then run this again."
            )
            return

        self.stdout.write("Chats that wrote to the bot:")
        for chat_id, chat in chats.items():
            name = (
                chat.get("title")
                or " ".join(
                    part for part in (
                        chat.get("first_name"),
                        chat.get("last_name"),
                    ) if part
                )
                or chat.get("username")
                or ""
            )
            self.stdout.write(
                f"  {chat_id}  {chat.get('type')}  {name}"
            )

        self.stdout.write(
            "Set TELEGRAM_CHAT_IDS to the id(s) that should get alerts, "
            "separated by commas."
        )
