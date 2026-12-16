from django.db import models

from apps.professionals.models import HealthcareProfessional

class Appointment(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Agendada"
        COMPLETED = "completed", "Concluída"
        CANCELLED = "cancelled", "Cancelada"

    professional = models.ForeignKey(
        HealthcareProfessional,
        on_delete=models.PROTECT,
        related_name="appointments",
        verbose_name="Pessoa profissional",
    )
    scheduled_at = models.DateTimeField("Data da consulta")
    status = models.CharField(
        "Status",
        max_length=20,
        choices=Status.choices,
        default=Status.SCHEDULED,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["scheduled_at"]
        verbose_name = "Consulta"
        verbose_name_plural = "Consultas"

    def __str__(self) -> str:
        return f"Consulta #{self.pk} - {self.professional.social_name} em {self.scheduled_at:%Y-%m-%d %H:%M}"