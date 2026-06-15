from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(ModelAdmin):
    list_display = (
        "name",
        "service",
        "date",
        "is_responded",
        "created_at",
    )
    list_editable = ("is_responded",)
    list_filter = ("is_responded", "is_active", "date", "service")
    search_fields = ("name", "email", "service", "message")
    ordering = ("-created_at",)
    date_hierarchy = "created_at"
    readonly_fields = (
        "name",
        "email",
        "service",
        "date",
        "message",
        "created_at",
        "updated_at",
    )
    fieldsets = (
        (
            "Appointment Request",
            {
                "fields": (
                    "name",
                    "email",
                    "service",
                    "date",
                    "message",
                )
            },
        ),
        (
            "Management",
            {
                "fields": (
                    "is_responded",
                    "is_active",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )

    def has_add_permission(self, request):
        return False
