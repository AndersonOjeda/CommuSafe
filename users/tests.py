from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User


class AuthenticationFlowTests(APITestCase):
    def setUp(self):
        self.register_url = reverse("auth-register")
        self.login_url = reverse("auth-login")
        self.profile_url = reverse("auth-profile")
        self.refresh_url = reverse("auth-refresh")

        self.user = User.objects.create_user(
            email="juan@example.com",
            password="StrongPass123!",
            nombre_completo="Juan Gomez",
            rol=User.Roles.RESIDENTE,
        )

    def test_user_registration(self):
        payload = {
            "nombre_completo": "Maria Perez",
            "email": "maria@example.com",
            "rol": User.Roles.VIGILANCIA,
            "password": "StrongPass123!",
        }
        response = self.client.post(self.register_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(email="maria@example.com").exists())
        self.assertEqual(response.data["user"]["rol"], User.Roles.VIGILANCIA)

    def test_registration_rejects_duplicated_email(self):
        payload = {
            "nombre_completo": "Maria Perez",
            "email": "juan@example.com",
            "rol": User.Roles.RESIDENTE,
            "password": "StrongPass123!",
        }
        response = self.client.post(self.register_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)

    def test_login_returns_tokens(self):
        response = self.client.post(
            self.login_url,
            {"email": "juan@example.com", "password": "StrongPass123!"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
        self.assertEqual(response.data["user"]["email"], "juan@example.com")

    def test_refresh_returns_new_access_token(self):
        login_response = self.client.post(
            self.login_url,
            {"email": "juan@example.com", "password": "StrongPass123!"},
            format="json",
        )
        response = self.client.post(
            self.refresh_url,
            {"refresh": login_response.data["refresh"]},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)

    def test_authenticated_user_can_access_profile(self):
        login_response = self.client.post(
            self.login_url,
            {"email": "juan@example.com", "password": "StrongPass123!"},
            format="json",
        )
        access_token = login_response.data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["email"], "juan@example.com")
        self.assertEqual(response.data["nombre_completo"], "Juan Gomez")

    def test_profile_requires_authentication(self):
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
