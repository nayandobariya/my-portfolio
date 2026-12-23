from django.conf import settings


def site_context(request):
    return {
        "site_name": settings.SITE_NAME,
        "site_url": settings.SITE_URL,
        "contact_email": settings.CONTACT_EMAIL,
        "contact_phone": settings.CONTACT_PHONE,
        "github_url": settings.GITHUB_URL,
        "linkedin_url": settings.LINKEDIN_URL,
        "woodix_url": getattr(settings, "WOODIX_URL", "https://www.woodix.software"),
    }
