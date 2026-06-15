from rest_framework import serializers
from .models import Appointment

class AppointmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = (
            "id",
            "name",
            "email",
            "service",
            "date",
            "message",
        )
        read_only_fields = ("id",)
