from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(ModelAdmin):
    list_display = ("name", "service", "date", "is_responded", "is_active", "created_at")
    list_filter = ("is_responded", "is_active", "date", "service")
    search_fields = ("name", "email", "service", "message")
    readonly_fields = ("created_at", "updated_at")
