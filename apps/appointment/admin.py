from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(ModelAdmin):
    list_display = ("name", "service", "preferred_date", "preferred_time", "status")
    list_filter = ("status", "preferred_date", "service")
    search_fields = ("name", "email", "phone_number", "service")
    readonly_fields = ("created_at", "updated_at")
