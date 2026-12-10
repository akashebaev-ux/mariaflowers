"""
Russian and Kazakh translations for products and categories that were
added on the live site after 0005. Only empty fields are filled, so
translations entered in the admin are never overwritten.
"""

from django.db import migrations


CATEGORIES = {
    "deals": {
        "friendly_name_ru": "Специальные предложения",
        "friendly_name_kk": "Арнайы ұсыныстар",
    },
}

PRODUCTS = {
    "MF-PEO-PINK-001": {
        "name_ru": "Букет розовых пионов",
        "name_kk": "Қызғылт пиондар гүлшоғы",
        "description_ru": (
            "Красивый букет нежно-розовых пионов, бережно собранный, "
            "чтобы получился элегантный и романтичный подарок. "
            "Идеально подходит для дня рождения, годовщины, праздника "
            "или просто чтобы сделать чей-то день особенным."
        ),
        "description_kk": (
            "Нәзік қызғылт пиондардан ұқыпты құрастырылған әдемі "
            "гүлшоқ — талғампаз әрі романтикалық сыйлық. Туған күнге, "
            "мерейтойға, мерекеге немесе біреудің күнін ерекше ету "
            "үшін тамаша таңдау."
        ),
    },
    "MF-OFFER-YELLOW-TEDDY-001": {
        "name_ru": "Плюшевый мишка + жёлтые розы",
        "name_kk": "Ойыншық аю + сары раушандар",
        "description_ru": (
            "Яркий подарочный набор: красивый букет свежих жёлтых роз "
            "и мягкий плюшевый мишка. Идеально подходит для дня "
            "рождения, поздравлений, дружеского подарка, праздника "
            "или просто чтобы поднять кому-то настроение."
        ),
        "description_kk": (
            "Көңілді сыйлық жиынтығы: балғын сары раушандардан "
            "жасалған әдемі гүлшоқ пен жұмсақ ойыншық аю. Туған күнге, "
            "құттықтауға, достыққа, мерекеге немесе біреудің көңілін "
            "көтеру үшін тамаша таңдау."
        ),
    },
}


def _fill(instance, values):
    changed = []
    for field, value in values.items():
        if not getattr(instance, field):
            setattr(instance, field, value)
            changed.append(field)
    if changed:
        instance.save(update_fields=changed)


def add_translations(apps, schema_editor):
    Category = apps.get_model("products", "Category")
    Product = apps.get_model("products", "Product")

    for name, values in CATEGORIES.items():
        for category in Category.objects.filter(name=name):
            _fill(category, values)

    for sku, values in PRODUCTS.items():
        for product in Product.objects.filter(sku=sku):
            _fill(product, values)


class Migration(migrations.Migration):

    dependencies = [
        ("products", "0006_convert_prices_to_tenge"),
    ]

    operations = [
        migrations.RunPython(add_translations, migrations.RunPython.noop),
    ]
