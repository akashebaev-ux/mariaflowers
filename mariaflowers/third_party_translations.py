"""
Customer-facing strings from django-allauth and Django itself.

django-allauth ships no Kazakh translation and Django's Kazakh catalogue
is incomplete, so the login, signup and password forms would show some
English text. Listing the strings here makes ``makemessages`` copy them
into this project's catalogues (``locale/``), whose translations take
precedence over the ones bundled with installed packages.

This module only marks strings for translation; it is never imported.
"""
from django.utils.translation import (
    gettext_noop,
    ngettext_lazy,
    pgettext_lazy,
)


ALLAUTH_STRINGS = [
    pgettext_lazy("field label", "Login"),
    gettext_noop("Username can not be used. Please use other username."),
    gettext_noop("Too many failed login attempts. Try again later."),
    gettext_noop("A user is already registered with this e-mail address."),
    gettext_noop("Password must be a minimum of {0} characters."),
    gettext_noop("You must type the same password each time."),
    gettext_noop("Password"),
    gettext_noop("Remember Me"),
    gettext_noop("This account is currently inactive."),
    gettext_noop(
        "The e-mail address and/or password you specified are not correct."
    ),
    gettext_noop(
        "The username and/or password you specified are not correct."
    ),
    gettext_noop("E-mail address"),
    gettext_noop("E-mail"),
    gettext_noop("Username"),
    gettext_noop("Username or e-mail"),
    gettext_noop("E-mail (again)"),
    gettext_noop("E-mail address confirmation"),
    gettext_noop("E-mail (optional)"),
    gettext_noop("You must type the same email each time."),
    gettext_noop("Password (again)"),
    gettext_noop(
        "This e-mail address is already associated with this account."
    ),
    gettext_noop(
        "This e-mail address is already associated with another account."
    ),
    gettext_noop("Current Password"),
    gettext_noop("New Password"),
    gettext_noop("New Password (again)"),
    gettext_noop("Please type your current password."),
    gettext_noop("The e-mail address is not assigned to any user account"),
    gettext_noop("The password reset token was invalid."),
]


DJANGO_STRINGS = [
    gettext_noop("This field is required."),
    gettext_noop("Enter a valid email address."),
    gettext_noop("This password is too common."),
    gettext_noop("This password is entirely numeric."),
    gettext_noop("The password is too similar to the %(verbose_name)s."),
    ngettext_lazy(
        "This password is too short. It must contain at least "
        "%(min_length)d character.",
        "This password is too short. It must contain at least "
        "%(min_length)d characters.",
        "min_length",
    ),
    gettext_noop("username"),
    gettext_noop("email address"),
    gettext_noop("first name"),
    gettext_noop("last name"),
]
