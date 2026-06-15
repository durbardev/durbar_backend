from datetime import date

from django.test import TestCase
from django.urls import reverse
from rest_framework import status

from .models import Appointment


class AppointmentApiTests(TestCase):
    def test_public_can_create_appointment(self):
        response = self.client.post(
            reverse("appointment:create"),
            {
                "name": "Test Client",
                "email": "client@example.com",
                "service": "Web Development",
                "date": date.today().isoformat(),
                "message": "A few project details.",
            },
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Appointment.objects.count(), 1)
        appointment = Appointment.objects.get()
        self.assertFalse(appointment.is_responded)
        self.assertTrue(appointment.is_active)

    def test_public_cannot_submit_an_invalid_service(self):
        response = self.client.post(
            reverse("appointment:create"),
            {
                "name": "Test Client",
                "email": "client@example.com",
                "service": "Consultation",
                "date": date.today().isoformat(),
            },
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("service", response.json()["errors"])

    def test_public_cannot_set_backend_tracking_fields(self):
        response = self.client.post(
            reverse("appointment:create"),
            {
                "name": "Test Client",
                "email": "client@example.com",
                "service": "Full Package",
                "date": date.today().isoformat(),
                "is_responded": True,
                "is_active": False,
            },
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        appointment = Appointment.objects.get()
        self.assertFalse(appointment.is_responded)
        self.assertTrue(appointment.is_active)
