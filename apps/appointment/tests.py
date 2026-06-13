from datetime import date, time

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status

from .models import Appointment


class AppointmentApiTests(TestCase):
    def test_public_can_create_appointment_without_phone_or_time(self):
        response = self.client.post(
            reverse("appointment:create"),
            {
                "name": "Test Client",
                "email": "client@example.com",
                "service": "Consultation",
                "preferred_date": date.today().isoformat(),
                "message": "A few project details.",
            },
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_public_can_create_appointment(self):
        response = self.client.post(
            reverse("appointment:create"),
            {
                "name": "Test Client",
                "email": "client@example.com",
                "phone_number": "0123456789",
                "service": "Consultation",
                "preferred_date": date.today().isoformat(),
                "preferred_time": time(10, 0).isoformat(),
            },
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Appointment.objects.count(), 1)

    def test_public_cannot_access_management_list(self):
        response = self.client.get(reverse("appointment:list"))

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_staff_can_access_management_list(self):
        staff_user = get_user_model().objects.create_superuser(
            email="admin@example.com",
            password="test-password",
        )
        self.client.force_login(staff_user)

        response = self.client.get(reverse("appointment:list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
