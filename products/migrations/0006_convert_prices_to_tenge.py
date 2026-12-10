"""
Convert product prices from US dollars to Kazakhstani tenge.

The shop now charges in tenge. Prices are multiplied by a fixed rate
of 500 tenge per dollar and rounded to whole tenge. Individual prices
can be adjusted afterwards in the admin.
"""

from decimal import ROUND_HALF_UP, Decimal

from django.db import migrations


TENGE_PER_DOLLAR = Decimal("500")


def _convert(apps, factor):
    Product = apps.get_model("products", "Product")

    for product in Product.objects.all():
        product.price = (product.price * factor).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )
        product.extra_flower_price = (
            product.extra_flower_price * factor
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )
        product.save(update_fields=["price", "extra_flower_price"])


def dollars_to_tenge(apps, schema_editor):
    _convert(apps, TENGE_PER_DOLLAR)


def tenge_to_dollars(apps, schema_editor):
    _convert(apps, Decimal("1") / TENGE_PER_DOLLAR)


class Migration(migrations.Migration):

    dependencies = [
        ("products", "0005_product_category_translations"),
    ]

    operations = [
        migrations.RunPython(dollars_to_tenge, tenge_to_dollars),
    ]
