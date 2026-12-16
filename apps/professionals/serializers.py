import html

from rest_framework import serializers

from apps.professionals.models import HealthcareProfessional


class HealthcareProfessionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = HealthcareProfessional
        fields = [
            "id",
            "social_name",
            "profession",
            "address",
            "contact",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_social_name(self, value: str) -> str:
        cleaned = html.escape(value.strip())
        if len(cleaned) < 2:
            raise serializers.ValidationError(
                "O nome social deve ter pelo menos 2 caracteres."
            )
        return cleaned

    def validate_profession(self, value: str) -> str:
        cleaned = html.escape(value.strip())
        if len(cleaned) < 2:
            raise serializers.ValidationError(
                "A profissão deve ter pelo menos 2 caracteres."
            )
        return cleaned

    def validate_address(self, value: str) -> str:
        cleaned = html.escape(value.strip())
        if len(cleaned) < 5:
            raise serializers.ValidationError(
                "O endereço deve ter pelo menos 5 caracteres."
            )
        return cleaned

    def validate_contact(self, value: str) -> str:
        cleaned = html.escape(value.strip())
        if len(cleaned) < 5:
            raise serializers.ValidationError(
                "O contacto deve ter pelo menos 5 caracteres."
            )
        return cleaned
