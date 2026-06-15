from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from utils.helpers import success, error

from .serializers import AppointmentCreateSerializer


class AppointmentCreateView(APIView):
    permission_classes = (AllowAny,)

    def post(self, request):
        serializer = AppointmentCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success(
                status_code=201,
                message="Appointment created successfully.",
                data=serializer.data,
            )
        return error(
            status_code=400,
            message="Failed to create appointment.",
            errors=serializer.errors,
        )
