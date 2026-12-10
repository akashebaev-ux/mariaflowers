import datetime
from decimal import Decimal
from unittest import mock

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from products.models import Category, Product


# 18:00 in Almaty (UTC+5) on 10 May 2030.
NOW = datetime.datetime(2030, 5, 10, 13, 0, tzinfo=datetime.timezone.utc)


@mock.patch("django.utils.timezone.now", return_value=NOW)
class ExactDeliveryTimeTests(TestCase):
    """Customers choose an exact delivery time, at least 1 hour ahead."""

    def setUp(self):
        category = Category.objects.create(
            name="Roses",
            friendly_name="Roses",
        )
        self.product = Product.objects.create(
            category=category,
            name="Red Roses Bouquet",
            description="Red roses.",
            price=Decimal("15000.00"),
        )

    def add(self, date, time):
        return self.client.post(
            reverse("add_to_bag", args=[self.product.id]),
            {
                "quantity": 1,
                "extra_flowers": 0,
                "delivery_date": date,
                "delivery_time": time,
                "redirect_url": reverse("view_bag"),
            },
            follow=True,
        )

    def messages(self, response):
        return [str(m) for m in response.context["messages"]]

    def test_local_time_is_kazakhstan(self, _now):
        self.assertEqual(
            timezone.localtime().strftime("%H:%M"),
            "18:00",
        )

    def test_time_one_hour_ahead_is_accepted(self, _now):
        self.add("2030-05-10", "19:00")

        self.assertEqual(
            self.client.session["delivery_details"],
            {"delivery_date": "2030-05-10", "delivery_time": "19:00"},
        )
        self.assertIn(str(self.product.id), self.client.session["bag"])

    def test_time_less_than_one_hour_ahead_is_rejected(self, _now):
        response = self.add("2030-05-10", "18:59")

        self.assertNotIn("bag", self.client.session)
        self.assertIn(
            "Delivery must be at least 1 hour from now. "
            "The earliest available time is 19:00 on 10 May 2030.",
            self.messages(response),
        )

    def test_any_time_of_day_or_night_is_accepted(self, _now):
        for time in ["23:45", "03:10"]:
            with self.subTest(time=time):
                date = "2030-05-10" if time == "23:45" else "2030-05-11"
                self.add(date, time)
                self.assertEqual(
                    self.client.session["delivery_details"]["delivery_time"],
                    time,
                )

    def test_past_date_is_rejected(self, _now):
        response = self.add("2030-05-09", "20:00")

        self.assertNotIn("bag", self.client.session)
        self.assertTrue(self.messages(response))

    def test_invalid_time_is_rejected(self, _now):
        response = self.add("2030-05-11", "09:00-11:00")

        self.assertIn(
            "Please select a valid delivery time.",
            self.messages(response),
        )

    def test_product_page_limits_the_earliest_time(self, _now):
        response = self.client.get(
            reverse("product_detail", args=[self.product.id])
        )

        self.assertContains(response, 'type="time"')
        self.assertContains(response, 'min="2030-05-10"')
        self.assertContains(response, 'data-earliest-time="19:00"')

    def test_delivery_can_be_changed_from_the_bag(self, _now):
        self.add("2030-05-10", "19:00")

        self.client.post(
            reverse("update_delivery"),
            {"delivery_date": "2030-05-12", "delivery_time": "10:30"},
        )

        self.assertEqual(
            self.client.session["delivery_details"],
            {"delivery_date": "2030-05-12", "delivery_time": "10:30"},
        )

    def test_checkout_sends_back_to_bag_when_time_is_too_soon(self, now):
        self.add("2030-05-10", "19:00")

        # The customer waits 30 minutes before going to checkout.
        now.return_value = NOW + datetime.timedelta(minutes=30)

        response = self.client.get(reverse("checkout"))
        self.assertRedirects(response, reverse("view_bag"))

        response = self.client.post(
            reverse("cache_checkout_data"),
            {"client_secret": "pi_123_secret_456"},
        )
        self.assertEqual(response.status_code, 400)

        bag_page = self.client.get(reverse("view_bag"))
        self.assertContains(
            bag_page,
            "Your delivery time is now less than 1 hour away.",
        )
