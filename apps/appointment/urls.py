from django.urls import path

from .views import AppointmentCreateView, AppointmentDetailView, AppointmentListView


app_name = "appointment"

urlpatterns = [
    path("appointments/", AppointmentCreateView.as_view(), name="create"),
    path("appointments/manage/", AppointmentListView.as_view(), name="list"),
    path("appointments/manage/<int:pk>/", AppointmentDetailView.as_view(), name="detail"),
]
