from django.shortcuts import render, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.translation import gettext as _

from .models import UserProfile
from .forms import UserProfileForm

from checkout.models import Order
from checkout.utils import complete_expired_orders


@login_required
def profile(request):
    """Display the user's profile."""
    profile = get_object_or_404(
        UserProfile.objects.select_related('user'),
        user=request.user
    )

    # Update expired orders for this user
    complete_expired_orders(profile)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                _('Profile updated successfully')
            )
        else:
            messages.error(
                request,
                _('Update failed. Please ensure the form is valid.')
            )
    else:
        form = UserProfileForm(instance=profile)

    orders = (
        profile.orders
        .all()
        .prefetch_related('lineitems__product')
        .order_by('-date')
    )

    template = 'profiles/profile.html'

    context = {
        'form': form,
        'orders': orders,
        'on_profile_page': True,
    }

    return render(request, template, context)


@login_required
def order_history(request, order_number):
    """Display a previous order belonging to the logged-in user."""
    order = get_object_or_404(
        Order,
        order_number=order_number,
        user_profile__user=request.user,
    )

    messages.info(
        request,
        _(
            'This is a past confirmation for order number %(number)s. '
            'A confirmation email was sent on the order date.'
        ) % {'number': order_number}
    )

    template = 'checkout/checkout_success.html'

    context = {
        'order': order,
        'from_profile': True,
    }

    return render(request, template, context)
