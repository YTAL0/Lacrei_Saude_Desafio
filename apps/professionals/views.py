from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.appointments.serializers import AppointmentSerializer
from apps.professionals.models import HealthcareProfessional
from apps.professionals.serializers import HealthcareProfessionalSerializer


class HealthcareProfessionalViewSet(viewsets.ModelViewSet):
    queryset = HealthcareProfessional.objects.all()
    serializer_class = HealthcareProfessionalSerializer

    @action(detail=True, methods=["get"], url_path="appointments")
    def appointments(self, request, pk=None):
        professional = get_object_or_404(HealthcareProfessional, pk=pk)
        queryset = professional.appointments.all()
        serializer = AppointmentSerializer(queryset, many=True)
        return Response(serializer.data)
