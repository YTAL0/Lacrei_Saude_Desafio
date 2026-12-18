from rest_framework import viewsets

from apps.appointments.models import Appointment
from apps.appointments.serializers import AppointmentSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer

    def get_queryset(self):
        queryset = Appointment.objects.select_related("professional").all()
        professional_id = self.request.query_params.get("professional")
        if professional_id is not None:
            queryset = queryset.filter(professional_id=professional_id)
        return queryset
