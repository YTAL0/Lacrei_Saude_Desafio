from django.db import models


class HealthcareProfessional(models.Model):
    social_name = models.CharField("Nome social", max_length=150)
    profession = models.CharField("Profissão", max_length=120)
    address = models.CharField("Endereço", max_length=255)
    contact = models.CharField("Contato", max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Pessoa profissional da saúde"
        verbose_name_plural = "Pessoas profissionais da saúde"

    def __str__(self) -> str:
        return f"{self.social_name} ({self.profession})"
