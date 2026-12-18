from django.conf import settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.professionals.models import HealthcareProfessional


class HealthcareProfessionalAPITests(APITestCase):
    def setUp(self):
        self.client.credentials(HTTP_X_API_KEY=settings.API_AUTH_KEY)
        self.list_url = reverse("professional-list")
        self.payload = {
            "social_name": "Dra. Marina Silva",
            "profession": "Psicóloga",
            "address": "Rua das Flores, 123 - Fortaleza/CE",
            "contact": "(85) 99999-0000",
        }

    def test_requires_api_key(self):
        self.client.credentials()
        response = self.client.get(self.list_url)
        self.assertIn(
            response.status_code,
            (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN),
        )

    def test_rejects_invalid_api_key(self):
        self.client.credentials(HTTP_X_API_KEY="chave-invalida")
        response = self.client.get(self.list_url)
        self.assertIn(
            response.status_code,
            (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN),
        )

    def test_crud_professional_and_sanitization(self):
        payload = {**self.payload, "social_name": "  <script>Ana</script>  "}
        create_resp = self.client.post(self.list_url, payload, format="json")
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_resp.data["social_name"], "&lt;script&gt;Ana&lt;/script&gt;")

        prof_id = create_resp.data["id"]
        detail_url = reverse("professional-detail", args=[prof_id])

        list_resp = self.client.get(self.list_url)
        self.assertEqual(list_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_resp.data), 1)

        patch_resp = self.client.patch(detail_url, {"profession": "Psiquiatra"}, format="json")
        self.assertEqual(patch_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_resp.data["profession"], "Psiquiatra")

        delete_resp = self.client.delete(detail_url)
        self.assertEqual(delete_resp.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(HealthcareProfessional.objects.filter(pk=prof_id).exists())

    def test_validation_error_missing_fields(self):
        response = self.client.post(self.list_url, {"social_name": "A"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
