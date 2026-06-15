from django.urls import path

from .views import AppointmentCreateView


app_name = "appointment"

urlpatterns = [
    path("appointments/", AppointmentCreateView.as_view(), name="create"),
]
