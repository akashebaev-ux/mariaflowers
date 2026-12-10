from decimal import Decimal

from django.conf import settings
from django.core import mail
from django.test import RequestFactory, TestCase
from django.urls import reverse
from django.utils import translation

from checkout.models import Order
from checkout.webhook_handler import StripeWH_Handler
from products.models import Category, Product


class LanguageSwitchingTests(TestCase):
    """The site can be viewed in English, Russian and Kazakh."""

    def test_english_is_the_default_language(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, '<html lang="en">')
        self.assertContains(response, "Shop Flowers")

    def test_language_dropdown_lists_all_languages(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, reverse("set_language"))
        for name in ["English", "Русский", "Қазақ"]:
            self.assertContains(response, name)

    def test_choosing_russian_translates_the_site(self):
        response = self.client.post(
            reverse("set_language"),
            {"language": "ru", "next": reverse("view_bag")},
        )

        self.assertRedirects(
            response,
            reverse("view_bag"),
            fetch_redirect_response=False,
        )
        self.assertEqual(
            self.client.cookies[settings.LANGUAGE_COOKIE_NAME].value,
            "ru",
        )

        response = self.client.get(reverse("view_bag"))

        self.assertContains(response, '<html lang="ru">')
        self.assertContains(response, "Ваша корзина пуста.")

    def test_choosing_kazakh_translates_the_site(self):
        self.client.post(reverse("set_language"), {"language": "kk"})

        response = self.client.get(reverse("view_bag"))

        self.assertContains(response, '<html lang="kk">')
        self.assertContains(response, "Себетіңіз бос.")

    def test_browser_language_is_used_when_nothing_was_chosen(self):
        response = self.client.get(
            reverse("home"),
            HTTP_ACCEPT_LANGUAGE="kk",
        )

        self.assertContains(response, '<html lang="kk">')

    def test_unsupported_language_falls_back_to_english(self):
        response = self.client.get(
            reverse("home"),
            HTTP_ACCEPT_LANGUAGE="de",
        )

        self.assertContains(response, '<html lang="en">')


class TranslatedPageTests(TestCase):
    """Long content pages have a full translated copy per language."""

    pages = [
        ("faq", "Частые вопросы", "Жиі қойылатын сұрақтар"),
        ("about", "Больше, чем просто цветы", "Жай гүлдерден де артық"),
        ("privacy_policy", "Политика конфиденциальности",
         "Құпиялылық саясаты"),
        ("terms_conditions", "Условия использования", "Пайдалану шарттары"),
        ("delivery_policy", "Условия доставки", "Жеткізу шарттары"),
        ("refund_policy", "Возврат, возмещение и замена букета",
         "Қайтару, ақшаны қайтару және гүлшоқты ауыстыру"),
    ]

    def test_pages_are_translated(self):
        for url_name, russian, kazakh in self.pages:
            with self.subTest(page=url_name):
                url = reverse(url_name)
                self.assertContains(
                    self.client.get(url, HTTP_ACCEPT_LANGUAGE="ru"),
                    russian,
                )
                self.assertContains(
                    self.client.get(url, HTTP_ACCEPT_LANGUAGE="kk"),
                    kazakh,
                )

    def test_english_pages_are_unchanged(self):
        response = self.client.get(reverse("faq"))

        self.assertContains(response, "Frequently Asked Questions")


class ProductTranslationTests(TestCase):
    """Product and category text follows the visitor's language."""

    def setUp(self):
        self.category = Category.objects.create(
            name="Roses",
            friendly_name="Roses",
            friendly_name_ru="Розы",
            friendly_name_kk="Раушандар",
        )
        self.product = Product.objects.create(
            category=self.category,
            name="Red Roses Bouquet",
            name_ru="Букет красных роз",
            name_kk="Қызыл раушандар гүлшоғы",
            description="Red roses.",
            description_ru="Красные розы.",
            price=Decimal("30.00"),
        )

    def test_display_name_uses_active_language(self):
        expected = {
            "en": "Red Roses Bouquet",
            "ru": "Букет красных роз",
            "kk": "Қызыл раушандар гүлшоғы",
        }
        for language, name in expected.items():
            with self.subTest(language=language):
                with translation.override(language):
                    self.assertEqual(self.product.display_name, name)

    def test_missing_translation_falls_back_to_english(self):
        with translation.override("kk"):
            self.assertEqual(
                self.product.display_description,
                "Red roses.",
            )

    def test_category_display_name_uses_active_language(self):
        with translation.override("kk"):
            self.assertEqual(self.category.display_name, "Раушандар")

    def test_product_page_shows_translated_name(self):
        response = self.client.get(
            reverse("product_detail", args=[self.product.id]),
            HTTP_ACCEPT_LANGUAGE="ru",
        )

        self.assertContains(response, "Букет красных роз")
        self.assertContains(response, "Красные розы.")

    def test_search_matches_translated_names(self):
        response = self.client.get(
            reverse("products"),
            {"q": "красных"},
        )

        self.assertContains(response, "Red Roses Bouquet")

    def test_bag_messages_are_translated(self):
        response = self.client.post(
            reverse("add_to_bag", args=[self.product.id]),
            {
                "quantity": 1,
                "extra_flowers": 0,
                "delivery_date": "2099-01-01",
                "delivery_time": "12:00",
                "redirect_url": reverse("view_bag"),
            },
            HTTP_ACCEPT_LANGUAGE="ru",
            follow=True,
        )

        messages = [str(m) for m in response.context["messages"]]
        self.assertIn(
            "Букет красных роз с 0 дополнительными цветами "
            "добавлен в корзину",
            messages,
        )


class ConfirmationEmailLanguageTests(TestCase):
    """Order confirmation emails use the language the customer shopped in."""

    def setUp(self):
        self.order = Order.objects.create(
            full_name="Test Customer",
            email="customer@example.com",
            phone_number="123456789",
            country="KZ",
            town_or_city="Almaty",
            street_address1="Abay Avenue 1",
        )
        self.handler = StripeWH_Handler(RequestFactory().get("/"))

    def test_email_is_english_by_default(self):
        self.handler._send_confirmation_email(self.order)

        self.assertIn("Order Confirmation", mail.outbox[0].subject)
        self.assertIn("Thank you for choosing", mail.outbox[0].body)

    def test_email_uses_customer_language(self):
        self.handler.language = "kk"

        self.handler._send_confirmation_email(self.order)

        self.assertIn("тапсырысты растау", mail.outbox[0].subject)
        self.assertIn("Қазақстан", mail.outbox[0].body)


class StripeWebhookLanguageTests(TestCase):
    """
    The payment webhook reads the language from real Stripe objects
    (which do not support .get()) and sends the email in that language.
    """

    def test_paid_order_email_uses_language_from_stripe_metadata(self):
        import stripe

        order = Order.objects.create(
            full_name="Test Customer",
            email="customer@example.com",
            phone_number="123456789",
            country="KZ",
            town_or_city="Almaty",
            street_address1="Abay Avenue 1",
            original_bag="{}",
            stripe_pid="pi_test_123",
        )
        address = {
            "line1": "Abay Avenue 1",
            "line2": "",
            "city": "Almaty",
            "state": "",
            "postal_code": "",
            "country": "KZ",
        }
        event = stripe.Event.construct_from(
            {
                "id": "evt_test",
                "object": "event",
                "type": "payment_intent.succeeded",
                "data": {
                    "object": {
                        "id": "pi_test_123",
                        "object": "payment_intent",
                        "metadata": {
                            "bag": "{}",
                            "save_info": "false",
                            "username": "AnonymousUser",
                            "language": "ru",
                        },
                        "charges": {
                            "object": "list",
                            "data": [
                                {
                                    "object": "charge",
                                    "amount": 0,
                                    "billing_details": {
                                        "email": "customer@example.com",
                                    },
                                },
                            ],
                        },
                        "shipping": {
                            "name": "Test Customer",
                            "phone": "123456789",
                            "address": address,
                        },
                    },
                },
            },
            "sk_test",
        )

        handler = StripeWH_Handler(RequestFactory().post("/"))
        response = handler.handle_payment_intent_succeeded(event)

        self.assertEqual(response.status_code, 200)
        order.refresh_from_db()
        self.assertTrue(order.is_paid)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Спасибо", mail.outbox[0].body)
