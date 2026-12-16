from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.professionals.views import HealthcareProfessionalViewSet

router = DefaultRouter()
router.register(
    r"professionals", HealthcareProfessionalViewSet, basename="professional"
)

urlpatterns = [
    path("", include(router.urls)),
]
