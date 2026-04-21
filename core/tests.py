from django.test import SimpleTestCase
from django.urls import resolve, reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User


class FrontendDemoPageTests(SimpleTestCase):
    def test_home_route_points_to_frontend(self):
        resolved = resolve("/")
        self.assertEqual(resolved.view_name, "frontend-home")

    def test_frontend_demo_route_is_configured(self):
        resolved = resolve(reverse("frontend-demo"))
        self.assertEqual(resolved.view_name, "frontend-demo")


class AdminOnlyEndpointTests(APITestCase):
    def setUp(self):
        self.admin_user = User.objects.create_user(
            email="admin@example.com",
            password="StrongPass123!",
            nombre_completo="Admin Uno",
            rol=User.Roles.ADMINISTRADOR,
        )
        self.resident_user = User.objects.create_user(
            email="resident@example.com",
            password="StrongPass123!",
            nombre_completo="Residente Uno",
            rol=User.Roles.RESIDENTE,
        )
        self.url = reverse("admin-only-test")
        self.root_url = reverse("root-status")

    def test_root_endpoint_is_available(self):
        response = self.client.get(self.root_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["project"], "CommuSafe")

    def test_admin_can_access_endpoint(self):
        self.client.force_authenticate(user=self.admin_user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_non_admin_cannot_access_endpoint(self):
        self.client.force_authenticate(user=self.resident_user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
