from rest_framework import serializers

from .models import Appointment


class AppointmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = (
            "id",
            "name",
            "email",
            "phone_number",
            "service",
            "preferred_date",
            "preferred_time",
            "message",
        )
        read_only_fields = ("id",)


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = "__all__"
        read_only_fields = ("id", "created_at", "updated_at")
