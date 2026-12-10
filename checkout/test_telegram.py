from decimal import Decimal
from unittest import mock

import requests
from django.core.management import call_command
from django.test import TestCase, override_settings

from checkout.models import Order, OrderLineItem
from checkout.telegram import send_paid_order_telegram
from checkout.webhook_handler import notify_shop_about_paid_order
from products.models import Category, Product


TELEGRAM = {
    "TELEGRAM_BOT_TOKEN": "123:abc",
    "TELEGRAM_CHAT_IDS": ["111", "-222"],
}


@override_settings(**TELEGRAM)
@mock.patch("checkout.telegram.requests.post")
class TelegramOrderAlertTests(TestCase):
    """The shop gets a Telegram message for every paid order."""

    def setUp(self):
        category = Category.objects.create(
            name="Roses",
            friendly_name="Roses",
        )
        product = Product.objects.create(
            category=category,
            name="Red Roses Bouquet",
            description="Red roses.",
            price=Decimal("15000.00"),
        )
        self.order = Order.objects.create(
            full_name="Test Customer",
            email="customer@example.com",
            phone_number="+7 701 000 00 00",
            country="KZ",
            town_or_city="Almaty",
            street_address1="Abay Avenue 1",
            delivery_date="2030-05-10",
            delivery_time="19:30",
        )
        OrderLineItem.objects.create(
            order=self.order,
            product=product,
            quantity=1,
        )
        self.order.refresh_from_db()
        self.order.is_paid = True
        self.order.save()

    def test_paid_order_is_sent_to_every_chat(self, post):
        self.assertTrue(send_paid_order_telegram(self.order))

        self.assertEqual(post.call_count, 2)
        url = post.call_args_list[0].args[0]
        self.assertEqual(
            url,
            "https://api.telegram.org/bot123:abc/sendMessage",
        )
        chats = [c.kwargs["json"]["chat_id"] for c in post.call_args_list]
        self.assertEqual(chats, ["111", "-222"])

        text = post.call_args.kwargs["json"]["text"]
        self.assertIn("NEW PAID ORDER", text)
        self.assertIn(self.order.order_number, text)
        self.assertIn("Red Roses Bouquet", text)
        self.assertIn("Time: 19:30", text)
        self.assertIn("15 000 ₸", text)

    def test_alert_is_sent_only_once(self, post):
        send_paid_order_telegram(self.order)
        post.reset_mock()

        self.assertFalse(send_paid_order_telegram(self.order))
        post.assert_not_called()

    def test_unpaid_order_is_not_sent(self, post):
        self.order.is_paid = False

        self.assertFalse(send_paid_order_telegram(self.order))
        post.assert_not_called()

    def test_failed_alert_can_be_retried(self, post):
        post.side_effect = requests.ConnectionError()

        self.assertFalse(send_paid_order_telegram(self.order))
        self.order.refresh_from_db()
        self.assertIsNone(self.order.telegram_sent_at)

        post.side_effect = None
        self.assertTrue(send_paid_order_telegram(self.order))

    @override_settings(TELEGRAM_BOT_TOKEN="", TELEGRAM_CHAT_IDS=[])
    def test_nothing_is_sent_when_not_configured(self, post):
        self.assertFalse(send_paid_order_telegram(self.order))
        post.assert_not_called()

    @mock.patch(
        "checkout.webhook_handler.send_paid_order_whatsapp",
        side_effect=RuntimeError("WhatsApp is down"),
    )
    def test_whatsapp_failure_does_not_stop_telegram(self, _whatsapp, post):
        notify_shop_about_paid_order(self.order)

        self.assertEqual(post.call_count, 2)

    def test_setup_command_sends_test_message(self, post):
        call_command("telegram_setup", "--test", stdout=mock.MagicMock())

        self.assertIn(
            "alerts are working",
            post.call_args.kwargs["json"]["text"],
        )
