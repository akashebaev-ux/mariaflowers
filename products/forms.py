from django import forms
from .widgets import CustomClearableFileInput
from django.utils.translation import gettext_lazy as _

from .models import Product, Category


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = '__all__'
        labels = {
            'category': _('Category'),
            'sku': _('SKU'),
            'name': _('Name'),
            'name_ru': _('Name (Russian)'),
            'name_kk': _('Name (Kazakh)'),
            'description': _('Description'),
            'description_ru': _('Description (Russian)'),
            'description_kk': _('Description (Kazakh)'),
            'has_sizes': _('Has sizes'),
            'allows_greeting_message': _('Allows greeting message'),
            'price': _('Price'),
            'rating': _('Rating'),
            'image_url': _('Image URL'),
            'included_flower_count': _('Included flower count'),
            'extra_flower_price': _('Extra flower price'),
            'max_extra_flowers': _('Max extra flowers'),
        }
        help_texts = {
            'allows_greeting_message': _(
                'Allow customers to add a personalised message '
                'to this product'
            ),
            'included_flower_count': _(
                'Number of flowers included in the bouquet'
            ),
            'extra_flower_price': _('Price for each additional flower'),
            'max_extra_flowers': _('Maximum number of additional flowers'),
        }

    image = forms.ImageField(
        label=_('Image'),
        required=False,
        widget=CustomClearableFileInput,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        categories = Category.objects.all()
        friendly_names = [
            (c.id, c.display_name)
            for c in categories
        ]

        self.fields['category'].choices = friendly_names

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'border-black rounded-0'

        self.fields['sku'].widget.attrs['autocomplete'] = 'off'
        self.fields['name'].widget.attrs['autocomplete'] = 'off'
