from rest_framework import serializers

from apps.appointments.models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    professional_social_name = serializers.CharField(
        source="professional.social_name",
        read_only=True,
    )

    class Meta:
        model = Appointment
        fields = [
            "id",
            "professional",
            "professional_social_name",
            "scheduled_at",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "professional_social_name",
            "created_at",
            "updated_at",
        ]
