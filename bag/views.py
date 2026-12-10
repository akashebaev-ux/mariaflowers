import datetime

from django.contrib import messages
from django.shortcuts import (
    HttpResponse,
    get_object_or_404,
    redirect,
    render,
    reverse,
)
from django.utils.formats import date_format
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from products.models import Product

from .delivery import (
    TIME_FORMAT,
    earliest_delivery,
    is_available,
    parse_delivery,
)


MAX_GREETING_MESSAGE_LENGTH = 250
MAX_BAG_QUANTITY = 99


def view_bag(request):
    """Render the bag contents page."""

    return render(request, "bag/bag.html")


def _get_line_quantity(line_data):
    """
    Return the quantity from a bag line.

    This also supports older session data where the line value
    was stored directly as an integer.
    """

    if isinstance(line_data, dict):
        return line_data.get("quantity", 0)

    return line_data


def _create_line_data(quantity, greeting_message=""):
    """Create the dictionary stored for one customised bag line."""

    return {
        "quantity": quantity,
        "greeting_message": greeting_message,
    }


def _store_delivery_details(request, date_value, time_value):
    """
    Validate a delivery date and exact time and save them in the
    session. The time must be at least one hour from now.

    Return True if the details were saved.
    """

    try:
        datetime.date.fromisoformat((date_value or "").strip())
    except ValueError:
        messages.error(
            request,
            _("Please select a valid delivery date."),
        )
        return False

    delivery = parse_delivery(date_value, time_value)

    if delivery is None:
        messages.error(
            request,
            _("Please select a valid delivery time."),
        )
        return False

    if not is_available(delivery):
        earliest = earliest_delivery()
        messages.error(
            request,
            _(
                "Delivery must be at least 1 hour from now. "
                "The earliest available time is %(time)s on %(date)s."
            ) % {
                "time": earliest.strftime(TIME_FORMAT),
                "date": date_format(earliest, "j E Y"),
            },
        )
        return False

    request.session["delivery_details"] = {
        "delivery_date": delivery.date().isoformat(),
        "delivery_time": delivery.strftime(TIME_FORMAT),
    }

    request.session.modified = True

    return True


def _validate_delivery_details(request, product):
    """
    Validate the delivery date and time submitted from a product page.

    Bouquet products require delivery details. Greeting cards currently
    keep any delivery details that may already exist in the session.
    """

    if product.allows_greeting_message:
        return True

    return _store_delivery_details(
        request,
        request.POST.get("delivery_date", ""),
        request.POST.get("delivery_time", ""),
    )


@require_POST
def update_delivery(request):
    """Change the delivery date and time from the bag page."""

    if _store_delivery_details(
        request,
        request.POST.get("delivery_date", ""),
        request.POST.get("delivery_time", ""),
    ):
        messages.success(
            request,
            _("Your delivery date and time have been updated."),
        )

    return redirect(reverse("view_bag"))


def add_to_bag(request, item_id):
    """Add a product and its customisation to the shopping bag."""

    product = get_object_or_404(
        Product,
        pk=item_id,
    )

    redirect_url = request.POST.get(
        "redirect_url",
        reverse(
            "product_detail",
            args=[item_id],
        ),
    )

    if not _validate_delivery_details(
        request,
        product,
    ):
        return redirect(
            "product_detail",
            product_id=item_id,
        )

    try:
        quantity = int(
            request.POST.get(
                "quantity",
                1,
            )
        )

        extra_flowers = int(
            request.POST.get(
                "extra_flowers",
                0,
            )
        )
    except (TypeError, ValueError):
        messages.error(
            request,
            _("Invalid quantity selected."),
        )

        return redirect(
            "product_detail",
            product_id=item_id,
        )

    if quantity < 1 or quantity > MAX_BAG_QUANTITY:
        messages.error(
            request,
            _("Quantity must be between 1 and %(max)s.")
            % {"max": MAX_BAG_QUANTITY},
        )

        return redirect(
            "product_detail",
            product_id=item_id,
        )

    extra_flowers = max(
        0,
        min(
            extra_flowers,
            product.max_extra_flowers,
        ),
    )

    greeting_message = request.POST.get(
        "greeting_message",
        "",
    ).strip()

    if len(greeting_message) > MAX_GREETING_MESSAGE_LENGTH:
        messages.error(
            request,
            (
                _(
                    "The greeting card message cannot exceed "
                    "%(max)s characters."
                ) % {"max": MAX_GREETING_MESSAGE_LENGTH}
            ),
        )

        return redirect(
            "product_detail",
            product_id=item_id,
        )

    if not product.allows_greeting_message:
        greeting_message = ""

    size = request.POST.get(
        "product_size"
    )

    bag = request.session.get(
        "bag",
        {},
    )

    item_key = str(item_id)
    customisation_key = str(extra_flowers)

    if size:
        if item_key not in bag:
            bag[item_key] = {
                "items_by_size": {},
            }

        items_by_size = bag[item_key].setdefault(
            "items_by_size",
            {},
        )

        if size not in items_by_size:
            items_by_size[size] = {}

        size_items = items_by_size[size]

        if customisation_key in size_items:
            existing_line = size_items[
                customisation_key
            ]

            existing_quantity = _get_line_quantity(
                existing_line
            )

            updated_quantity = (
                existing_quantity + quantity
            )

            if updated_quantity > MAX_BAG_QUANTITY:
                messages.error(
                    request,
                    _(
                        "You can have a maximum of %(max)s "
                        "of this product in your bag."
                    ) % {"max": MAX_BAG_QUANTITY},
                )

                return redirect(redirect_url)

            size_items[customisation_key] = (
                _create_line_data(
                    updated_quantity,
                    greeting_message,
                )
            )

            messages.success(
                request,
                (
                    _(
                        "Updated size %(size)s %(name)s quantity "
                        "to %(quantity)s"
                    ) % {
                        "size": size.upper(),
                        "name": product.display_name,
                        "quantity": updated_quantity,
                    }
                ),
            )
        else:
            size_items[customisation_key] = (
                _create_line_data(
                    quantity,
                    greeting_message,
                )
            )

            if product.allows_greeting_message:
                success_message = _(
                    "Added size %(size)s %(name)s to your bag"
                ) % {
                    "size": size.upper(),
                    "name": product.display_name,
                }
            else:
                success_message = _(
                    "Added size %(size)s %(name)s with "
                    "%(extra)s additional flowers to your bag"
                ) % {
                    "size": size.upper(),
                    "name": product.display_name,
                    "extra": extra_flowers,
                }

            messages.success(
                request,
                success_message,
            )

    else:
        if item_key not in bag:
            bag[item_key] = {
                "items_by_customisation": {},
            }

        customisations = bag[item_key].setdefault(
            "items_by_customisation",
            {},
        )

        if customisation_key in customisations:
            existing_line = customisations[
                customisation_key
            ]

            existing_quantity = _get_line_quantity(
                existing_line
            )

            updated_quantity = (
                existing_quantity + quantity
            )

            if updated_quantity > MAX_BAG_QUANTITY:
                messages.error(
                    request,
                    _(
                        "You can have a maximum of %(max)s "
                        "of this product in your bag."
                    ) % {"max": MAX_BAG_QUANTITY},
                )

                return redirect(redirect_url)

            customisations[customisation_key] = (
                _create_line_data(
                    updated_quantity,
                    greeting_message,
                )
            )

            messages.success(
                request,
                (
                    _("Updated %(name)s quantity to %(quantity)s")
                    % {
                        "name": product.display_name,
                        "quantity": updated_quantity,
                    }
                ),
            )
        else:
            customisations[customisation_key] = (
                _create_line_data(
                    quantity,
                    greeting_message,
                )
            )

            if product.allows_greeting_message:
                success_message = _(
                    "Added %(name)s to your bag"
                ) % {"name": product.display_name}
            else:
                success_message = _(
                    "Added %(name)s with %(extra)s additional "
                    "flowers to your bag"
                ) % {
                    "name": product.display_name,
                    "extra": extra_flowers,
                }

            messages.success(
                request,
                success_message,
            )

    request.session["bag"] = bag
    request.session.modified = True

    return redirect(redirect_url)


def adjust_bag(request, item_id):
    """Adjust the quantity of a customised bag item."""

    product = get_object_or_404(
        Product,
        pk=item_id,
    )

    try:
        quantity = int(
            request.POST.get(
                "quantity",
                1,
            )
        )

        extra_flowers = int(
            request.POST.get(
                "extra_flowers",
                0,
            )
        )
    except (TypeError, ValueError):
        messages.error(
            request,
            _("Invalid quantity selected."),
        )

        return redirect(
            reverse("view_bag")
        )

    if quantity < 1 or quantity > MAX_BAG_QUANTITY:
        messages.error(
            request,
            _("Quantity must be between 1 and %(max)s.")
            % {"max": MAX_BAG_QUANTITY},
        )

        return redirect(
            reverse("view_bag")
        )

    size = request.POST.get(
        "product_size"
    )

    bag = request.session.get(
        "bag",
        {},
    )

    item_key = str(item_id)
    customisation_key = str(extra_flowers)

    if item_key not in bag:
        messages.error(
            request,
            _("This item is not in your bag."),
        )

        return redirect(
            reverse("view_bag")
        )

    if size:
        size_items = (
            bag[item_key]
            .get(
                "items_by_size",
                {},
            )
            .get(
                size,
                {},
            )
        )

        if customisation_key not in size_items:
            messages.error(
                request,
                _("This customised item is not in your bag."),
            )

            return redirect(
                reverse("view_bag")
            )

        existing_line = size_items[
            customisation_key
        ]

        if isinstance(existing_line, dict):
            greeting_message = existing_line.get(
                "greeting_message",
                "",
            )
        else:
            greeting_message = ""

        if quantity > 0:
            size_items[customisation_key] = (
                _create_line_data(
                    quantity,
                    greeting_message,
                )
            )

            messages.success(
                request,
                (
                    _(
                        "Updated size %(size)s %(name)s quantity "
                        "to %(quantity)s"
                    ) % {
                        "size": size.upper(),
                        "name": product.display_name,
                        "quantity": quantity,
                    }
                ),
            )
        else:
            size_items.pop(
                customisation_key,
                None,
            )

            if not size_items:
                bag[item_key][
                    "items_by_size"
                ].pop(
                    size,
                    None,
                )

            if not bag[item_key].get(
                "items_by_size"
            ):
                bag.pop(
                    item_key,
                    None,
                )

            messages.success(
                request,
                (
                    _("Removed size %(size)s %(name)s from your bag")
                    % {
                        "size": size.upper(),
                        "name": product.display_name,
                    }
                ),
            )

    else:
        customisations = bag[item_key].get(
            "items_by_customisation",
            {},
        )

        if customisation_key not in customisations:
            messages.error(
                request,
                _("This customised item is not in your bag."),
            )

            return redirect(
                reverse("view_bag")
            )

        existing_line = customisations[
            customisation_key
        ]

        if isinstance(existing_line, dict):
            greeting_message = existing_line.get(
                "greeting_message",
                "",
            )
        else:
            greeting_message = ""

        if quantity > 0:
            customisations[customisation_key] = (
                _create_line_data(
                    quantity,
                    greeting_message,
                )
            )

            messages.success(
                request,
                (
                    _("Updated %(name)s quantity to %(quantity)s")
                    % {
                        "name": product.display_name,
                        "quantity": quantity,
                    }
                ),
            )
        else:
            customisations.pop(
                customisation_key,
                None,
            )

            if not customisations:
                bag.pop(
                    item_key,
                    None,
                )

            messages.success(
                request,
                _("Removed %(name)s from your bag")
                % {"name": product.display_name},
            )

    request.session["bag"] = bag
    request.session.modified = True

    if not bag:
        request.session.pop(
            "delivery_details",
            None,
        )

    return redirect(
        reverse("view_bag")
    )


def remove_from_bag(request, item_id):
    """Remove one customised product line from the bag."""

    product = get_object_or_404(
        Product,
        pk=item_id,
    )

    try:
        extra_flowers = int(
            request.POST.get(
                "extra_flowers",
                0,
            )
        )
    except (TypeError, ValueError):
        extra_flowers = 0

    size = request.POST.get(
        "product_size"
    )

    bag = request.session.get(
        "bag",
        {},
    )

    item_key = str(item_id)
    customisation_key = str(extra_flowers)

    try:
        if size:
            size_items = (
                bag[item_key]
                .get(
                    "items_by_size",
                    {},
                )
                .get(
                    size,
                    {},
                )
            )

            size_items.pop(
                customisation_key,
                None,
            )

            if not size_items:
                bag[item_key][
                    "items_by_size"
                ].pop(
                    size,
                    None,
                )

            if not bag[item_key].get(
                "items_by_size"
            ):
                bag.pop(
                    item_key,
                    None,
                )

            messages.success(
                request,
                (
                    _("Removed size %(size)s %(name)s from your bag")
                    % {
                        "size": size.upper(),
                        "name": product.display_name,
                    }
                ),
            )

        else:
            customisations = bag[item_key].get(
                "items_by_customisation",
                {},
            )

            customisations.pop(
                customisation_key,
                None,
            )

            if not customisations:
                bag.pop(
                    item_key,
                    None,
                )

            messages.success(
                request,
                _("Removed %(name)s from your bag")
                % {"name": product.display_name},
            )

        request.session["bag"] = bag
        request.session.modified = True

        if not bag:
            request.session.pop(
                "delivery_details",
                None,
            )

        return HttpResponse(status=200)

    except (KeyError, TypeError) as error:
        messages.error(
            request,
            _("Error removing item: %(error)s") % {"error": error},
        )

        return HttpResponse(status=500)
