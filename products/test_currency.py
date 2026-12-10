from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from checkout.models import Order, OrderLineItem
from products.models import Category, Product
from products.templatetags.currency import format_tenge


class TengeTests(TestCase):
    """Prices are shown and charged in Kazakhstani tenge."""

    def setUp(self):
        category = Category.objects.create(
            name="Roses",
            friendly_name="Roses",
        )
        self.product = Product.objects.create(
            category=category,
            name="Red Roses Bouquet",
            description="Red roses.",
            price=Decimal("15250.00"),
        )

    def test_format_tenge(self):
        self.assertEqual(format_tenge(Decimal("15000")), "15 000 ₸")
        self.assertEqual(format_tenge(Decimal("2250.00")), "2 250 ₸")
        self.assertEqual(format_tenge(0), "0 ₸")
        self.assertEqual(format_tenge(Decimal("1234567.50")), "1 234 568 ₸")

    def test_product_page_shows_tenge(self):
        response = self.client.get(
            reverse("product_detail", args=[self.product.id])
        )

        self.assertContains(response, "15 250 ₸")
        self.assertNotContains(response, "$15")

    def test_free_delivery_banner_uses_tenge(self):
        response = self.client.get(reverse("home"))

        self.assertContains(
            response,
            "Free delivery on orders over 25 000 ₸!",
        )

    def test_delivery_cost_is_whole_tenge(self):
        order = Order.objects.create(
            full_name="Test Customer",
            email="customer@example.com",
            phone_number="123456789",
            country="KZ",
            town_or_city="Almaty",
            street_address1="Abay Avenue 1",
        )
        OrderLineItem.objects.create(
            order=order,
            product=self.product,
            quantity=1,
        )
        order.refresh_from_db()

        # 10% of 15 250 is 1 525.
        self.assertEqual(order.delivery_cost, Decimal("1525"))
        self.assertEqual(order.grand_total, Decimal("16775"))
