import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from .factories import EmployerFactory, JobSeekerFactory


@pytest.fixture
def api_client():
    return APIClient()


@pytest.mark.django_db
class TestRegistration:
    def test_register_job_seeker(self, api_client):
        url = reverse("accounts:register")
        data = {
            "username": "newseeker",
            "email": "seeker@example.com",
            "first_name": "Jane",
            "last_name": "Doe",
            "role": "job_seeker",
            "password": "SecurePass123!",
            "password_confirm": "SecurePass123!",
        }
        response = api_client.post(url, data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["role"] == "job_seeker"

    def test_register_employer_requires_company(self, api_client):
        url = reverse("accounts:register")
        data = {
            "username": "newemployer",
            "email": "employer@example.com",
            "first_name": "John",
            "last_name": "Smith",
            "role": "employer",
            "password": "SecurePass123!",
            "password_confirm": "SecurePass123!",
        }
        response = api_client.post(url, data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_password_mismatch_rejected(self, api_client):
        url = reverse("accounts:register")
        data = {
            "username": "testuser",
            "email": "test@example.com",
            "first_name": "Test",
            "last_name": "User",
            "role": "job_seeker",
            "password": "SecurePass123!",
            "password_confirm": "DifferentPass456!",
        }
        response = api_client.post(url, data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestAuthentication:
    def test_login_returns_tokens(self, api_client):
        user = JobSeekerFactory()
        url = reverse("accounts:login")
        response = api_client.post(url, {"username": user.username, "password": "testpass123"})
        assert response.status_code == status.HTTP_200_OK
        assert "access" in response.data
        assert "refresh" in response.data

    def test_profile_requires_auth(self, api_client):
        url = reverse("accounts:profile")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_authenticated_user_gets_profile(self, api_client):
        user = JobSeekerFactory()
        api_client.force_authenticate(user=user)
        url = reverse("accounts:profile")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data["username"] == user.username
