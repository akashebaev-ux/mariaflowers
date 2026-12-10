from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import select_template
from django.utils.translation import get_language
from django.views.decorators.csrf import csrf_exempt


def render_localized(request, template_name, context=None):
    """
    Render a long content page in the visitor's language.

    Translated copies live in ``templates/<language>/<template_name>``
    (for example ``templates/ru/faq.html``). The English template is
    used when no translated copy exists.
    """
    language = (get_language() or settings.LANGUAGE_CODE).split("-")[0]
    template = select_template([
        f"{language}/{template_name}",
        template_name,
    ])
    return HttpResponse(template.render(context or {}, request))


def sitemap_xml(request):
    """Serve the static sitemap.xml file."""
    sitemap_path = settings.BASE_DIR / "sitemap.xml"

    with open(sitemap_path, "r", encoding="utf-8") as sitemap_file:
        return HttpResponse(
            sitemap_file.read(),
            content_type="application/xml",
        )


def handler404(request, exception):
    """Error Handler 404 - Page Not Found."""
    return render(request, "errors/404.html", status=404)


def handler500(request):
    """Error Handler 500 - Internal Server Error."""
    return render(request, "errors/500.html", status=500)


def privacy_policy(request):
    """Display the Maria Flowers privacy policy."""
    return render_localized(request, "privacy_policy.html")


def terms_conditions(request):
    """Display the Maria Flowers terms and conditions."""
    return render_localized(request, "terms_conditions.html")


def delivery_policy(request):
    """Display the Maria Flowers delivery policy."""
    return render_localized(request, "delivery_policy.html")


def refund_policy(request):
    """Display the Maria Flowers returns and refunds policy."""
    return render_localized(request, "refund_policy.html")


def faq(request):
    """Display the Maria Flowers FAQ page."""
    return render_localized(request, "faq.html")


def about(request):
    """Display the Maria Flowers About Us page."""
    return render_localized(request, "about.html")


@csrf_exempt
def whatsapp_webhook(request):
    """Verify and receive WhatsApp webhook requests."""

    if request.method == "GET":
        mode = request.GET.get("hub.mode")
        token = request.GET.get("hub.verify_token")
        challenge = request.GET.get("hub.challenge")

        if (
            mode == "subscribe"
            and token == settings.WHATSAPP_VERIFY_TOKEN
        ):
            return HttpResponse(challenge, status=200)

        return HttpResponse("Verification failed", status=403)

    if request.method == "POST":
        # Meta sends WhatsApp events here.
        # We will process incoming messages/videos later.
        return HttpResponse(status=200)

    return HttpResponse(status=405)
