from django.urls import reverse_lazy


def get_site_title(request):
    from apps.system_setting.models import Identity

    identity = Identity.objects.filter(is_active=True).last()
    return identity.title if identity else "Durbar"


def get_site_favicon(request):
    from apps.system_setting.models import Identity

    identity = Identity.objects.filter(is_active=True).last()
    return identity.fav_icon.url if identity and identity.fav_icon else None


def get_site_favicons(request):
    favicon = get_site_favicon(request)
    return [{"href": favicon, "rel": "icon"}] if favicon else []


UNFOLD = {
    "SITE_TITLE": get_site_title,
    "SITE_HEADER": get_site_title,
    "SITE_SUBHEADER": "Administration",
    "SITE_URL": "/api/",
    "SITE_ICON": get_site_favicon,
    "SITE_FAVICONS": get_site_favicons,
    "SITE_SYMBOL": "settings",
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": False,
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "items": [
                    {
                        "title": "Dashboard",
                        "icon": "dashboard",
                        "link": reverse_lazy("admin:index"),
                    }
                ],
            },
            {
                "title": "Landing Page",
                "collapsible": True,
                "items": [
                    {
                        "title": "Hero Sections",
                        "icon": "view_carousel",
                        "link": reverse_lazy("admin:page_herosection_changelist"),
                    },
                    {
                        "title": "Trusted Brands",
                        "icon": "verified",
                        "link": reverse_lazy("admin:page_trustedbrand_changelist"),
                    },
                    {
                        "title": "Services Section",
                        "icon": "design_services",
                        "link": reverse_lazy("admin:page_servicessection_changelist"),
                    },
                    {
                        "title": "Process Section",
                        "icon": "account_tree",
                        "link": reverse_lazy("admin:page_processsection_changelist"),
                    },
                    {
                        "title": "Portfolio Section",
                        "icon": "work",
                        "link": reverse_lazy("admin:page_portfoliosection_changelist"),
                    },
                    {
                        "title": "Offer Section",
                        "icon": "sell",
                        "link": reverse_lazy("admin:page_offersection_changelist"),
                    },
                    {
                        "title": "Client Reviews Section",
                        "icon": "reviews",
                        "link": reverse_lazy(
                            "admin:page_clientreviewssection_changelist"
                        ),
                    },
                    {
                        "title": "Appointment Section",
                        "icon": "event_available",
                        "link": reverse_lazy(
                            "admin:page_appointmentsection_changelist"
                        ),
                    },
                ],
            },
            {
                "title": "Appointment",
                "collapsible": True,
                "items": [
                    {
                        "title": "Appointments",
                        "icon": "calendar_month",
                        "link": reverse_lazy("admin:appointment_appointment_changelist"),
                    },
                ],
            },
            {
                "items": [
                    {
                        "title": "Administrators",
                        "icon": "manage_accounts",
                        "link": reverse_lazy("admin:system_setting_user_changelist"),
                    },
                ],
            },
            {
                "title": "System Settings",
                "collapsible": True,
                "items": [
                    {
                        "title": "Identity",
                        "icon": "settings",
                        "link": reverse_lazy("admin:system_setting_identity_changelist"),
                    },
                    {
                        "title": "Social Media",
                        "icon": "public",
                        "link": reverse_lazy("admin:system_setting_socialmedia_changelist"),
                    },
                ],
            },
        ],
    },
}
