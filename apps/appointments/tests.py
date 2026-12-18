from django.conf import settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.appointments.models import Appointment
from apps.professionals.models import HealthcareProfessional


class AppointmentAPITests(APITestCase):
    def setUp(self):
        self.client.credentials(HTTP_X_API_KEY=settings.API_AUTH_KEY)
        self.prof_a = HealthcareProfessional.objects.create(
            social_name="Dr. Lucas Lima",
            profession="Clínico Geral",
            address="Av. Beira Mar, 500",
            contact="lucas@exemplo.org",
        )
        self.prof_b = HealthcareProfessional.objects.create(
            social_name="Dra. Sofia Rocha",
            profession="Endocrinologista",
            address="Rua Sol, 42",
            contact="sofia@exemplo.org",
        )
        self.list_url = reverse("appointment-list")

    def test_crud_appointments_and_filter_by_professional(self):
        payload = {
            "professional": self.prof_a.id,
            "scheduled_at": "2027-01-15T14:00:00-03:00",
            "status": "scheduled",
        }
        create_resp = self.client.post(self.list_url, payload, format="json")
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        appt_id = create_resp.data["id"]

        Appointment.objects.create(
            professional=self.prof_b,
            scheduled_at="2027-01-16T10:00:00-03:00",
        )

        # Filtro via query param
        query_resp = self.client.get(f"{self.list_url}?professional={self.prof_a.id}")
        self.assertEqual(query_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(query_resp.data), 1)
        self.assertEqual(query_resp.data[0]["professional"], self.prof_a.id)

        # Action dedicada por ID do profissional
        action_url = reverse("professional-appointments", args=[self.prof_a.id])
        action_resp = self.client.get(action_url)
        self.assertEqual(action_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(action_resp.data), 1)

        # Atualização e exclusão
        detail_url = reverse("appointment-detail", args=[appt_id])
        patch_resp = self.client.patch(detail_url, {"status": "completed"}, format="json")
        self.assertEqual(patch_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_resp.data["status"], "completed")

        delete_resp = self.client.delete(detail_url)
        self.assertEqual(delete_resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_professional_appointments_not_found(self):
        url = reverse("professional-appointments", args=[999999])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_create_appointment_invalid_professional(self):
        payload = {
            "professional": 999999,
            "scheduled_at": "2027-01-15T14:00:00-03:00",
        }
        response = self.client.post(self.list_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
