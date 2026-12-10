from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Q
from django.db.models.functions import Lower
from django.utils import timezone
from django.utils.translation import gettext as _

from .models import Product, Category
from .forms import ProductForm

# Create your views here.


def all_products(request):
    """ A view to show all products, including sorting and search queries """

    products = Product.objects.select_related('category').all()
    query = None
    categories = None
    sort = None
    direction = None

    if request.GET:
        if 'sort' in request.GET:
            sortkey = request.GET['sort']
            sort = sortkey

            if sortkey == 'name':
                sortkey = 'lower_name'
                products = products.annotate(
                    lower_name=Lower('name')
                )

            if sortkey == 'category':
                sortkey = 'category__name'

            if sortkey == 'rating':
                products = products.annotate(
                    review_rating=Avg(
                        'orderlineitem__review__rating'
                    )
                )
                sortkey = 'review_rating'

            if 'direction' in request.GET:
                direction = request.GET['direction']

                if direction == 'desc':
                    sortkey = f'-{sortkey}'

            products = products.order_by(sortkey)

        if 'category' in request.GET:
            categories = request.GET['category'].split(',')
            products = products.filter(
                category__name__in=categories
            )
            categories = Category.objects.filter(
                name__in=categories
            )

        if 'q' in request.GET:
            query = request.GET['q']

            if not query:
                messages.error(
                    request,
                    _("You didn't enter any search criteria!")
                )
                return redirect(reverse('products'))

            queries = (
                Q(name__icontains=query)
                | Q(description__icontains=query)
                | Q(name_ru__icontains=query)
                | Q(description_ru__icontains=query)
                | Q(name_kk__icontains=query)
                | Q(description_kk__icontains=query)
            )

            products = products.filter(queries)

    current_sorting = f'{sort}_{direction}'

    context = {
        'products': products,
        'search_term': query,
        'current_categories': categories,
        'current_sorting': current_sorting,
    }

    return render(
        request,
        'products/products.html',
        context,
    )


def product_detail(request, product_id):
    """ A view to show individual product details """

    product = get_object_or_404(
        Product,
        pk=product_id,
    )

    reviews = (
        product.orderlineitem_set
        .filter(
            review__isnull=False,
        )
        .select_related(
            'review',
            'order',
        )
        .prefetch_related(
            'review__images',
            'review__reactions',
        )
        .order_by(
            '-review__created_at',
        )
    )

    reviewable_item = None

    if request.user.is_authenticated:
        reviewable_item = (
            product.orderlineitem_set
            .filter(
                order__user_profile__user=request.user,
                order__status='completed',
                review__isnull=True,
            )
            .order_by(
                '-order__date',
            )
            .first()
        )

    context = {
        'product': product,
        'reviews': reviews,
        'reviewable_item': reviewable_item,
        "today": timezone.localdate(),
    }

    return render(
        request,
        'products/product_detail.html',
        context,
    )


@login_required
def add_product(request):
    """ Add a product to the store """

    if not request.user.is_superuser:
        messages.error(
            request,
            _('Sorry, only store owners can do that.')
        )
        return redirect(reverse('home'))

    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
            product = form.save()

            messages.success(
                request,
                _('Successfully added product!')
            )

            return redirect(
                reverse(
                    'product_detail',
                    args=[product.id],
                )
            )
        else:
            messages.error(
                request,
                _(
                    'Failed to add product. '
                    'Please ensure the form is valid.'
                )
            )
    else:
        form = ProductForm()

    template = 'products/add_product.html'

    context = {
        'form': form,
    }

    return render(
        request,
        template,
        context,
    )


@login_required
def edit_product(request, product_id):
    """ Edit a product in the store """

    if not request.user.is_superuser:
        messages.error(
            request,
            _('Sorry, only store owners can do that.')
        )
        return redirect(reverse('home'))

    product = get_object_or_404(
        Product,
        pk=product_id,
    )

    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                _('Successfully updated product!')
            )

            return redirect(
                reverse(
                    'product_detail',
                    args=[product.id],
                )
            )
        else:
            messages.error(
                request,
                _(
                    'Failed to update product. '
                    'Please ensure the form is valid.'
                )
            )
    else:
        form = ProductForm(
            instance=product
        )

        messages.info(
            request,
            _('You are editing %(name)s') % {'name': product.name}
        )

    template = 'products/edit_product.html'

    context = {
        'form': form,
        'product': product,
    }

    return render(
        request,
        template,
        context,
    )


@login_required
def delete_product(request, product_id):
    """ Delete a product from the store after confirmation """

    if not request.user.is_superuser:
        messages.error(
            request,
            _('Sorry, only store owners can do that.')
        )
        return redirect(reverse('home'))

    product = get_object_or_404(
        Product,
        pk=product_id,
    )

    if request.method == 'POST':
        product_name = product.name

        product.delete()

        messages.success(
            request,
            _('%(name)s was permanently deleted!') % {'name': product_name}
        )

        return redirect(reverse('products'))

    context = {
        'product': product,
    }

    return render(
        request,
        'products/delete_product.html',
        context,
    )
