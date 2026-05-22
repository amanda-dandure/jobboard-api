import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.accounts.tests.factories import EmployerFactory, JobSeekerFactory, JobFactory
from apps.applications.models import Application


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def job():
    return JobFactory()


@pytest.fixture
def job_seeker():
    return JobSeekerFactory()


@pytest.mark.django_db
class TestApplyToJob:
    def test_seeker_can_apply(self, api_client, job, job_seeker):
        api_client.force_authenticate(user=job_seeker)
        url = reverse("jobs:apply-to-job", kwargs={"job_pk": job.pk})
        response = api_client.post(url, {"cover_letter": "I am a great fit."})
        assert response.status_code == status.HTTP_201_CREATED
        assert Application.objects.filter(applicant=job_seeker, job=job).exists()

    def test_employer_cannot_apply(self, api_client, job):
        employer = EmployerFactory()
        api_client.force_authenticate(user=employer)
        url = reverse("jobs:apply-to-job", kwargs={"job_pk": job.pk})
        response = api_client.post(url, {"cover_letter": "Hire me"})
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_cannot_apply_twice(self, api_client, job, job_seeker):
        api_client.force_authenticate(user=job_seeker)
        url = reverse("jobs:apply-to-job", kwargs={"job_pk": job.pk})
        api_client.post(url, {"cover_letter": "First attempt"})
        response = api_client.post(url, {"cover_letter": "Second attempt"})
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestApplicationList:
    def test_seeker_sees_own_applications(self, api_client, job, job_seeker):
        Application.objects.create(job=job, applicant=job_seeker)
        api_client.force_authenticate(user=job_seeker)
        url = reverse("applications:application-list")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK

    def test_employer_sees_received_applications(self, api_client, job):
        seeker = JobSeekerFactory()
        Application.objects.create(job=job, applicant=seeker)
        api_client.force_authenticate(user=job.employer)
        url = reverse("applications:application-list")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK


@pytest.mark.django_db
class TestStatusUpdate:
    def test_employer_can_update_status(self, api_client, job):
        seeker = JobSeekerFactory()
        application = Application.objects.create(job=job, applicant=seeker)
        api_client.force_authenticate(user=job.employer)
        url = reverse("applications:application-status", kwargs={"pk": application.pk})
        response = api_client.patch(url, {"status": "reviewing"})
        assert response.status_code == status.HTTP_200_OK
        application.refresh_from_db()
        assert application.status == "reviewing"
