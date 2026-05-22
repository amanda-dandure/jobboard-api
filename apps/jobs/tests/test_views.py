import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.accounts.tests.factories import EmployerFactory, JobSeekerFactory, JobFactory, CategoryFactory


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def employer():
    return EmployerFactory()


@pytest.fixture
def job_seeker():
    return JobSeekerFactory()


@pytest.mark.django_db
class TestJobList:
    def test_anyone_can_list_jobs(self, api_client):
        JobFactory.create_batch(3)
        url = reverse("jobs:job-list-create")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK

    def test_filter_by_location(self, api_client):
        JobFactory(location="Johannesburg")
        JobFactory(location="Cape Town")
        url = reverse("jobs:job-list-create")
        response = api_client.get(url, {"location": "johannesburg"})
        assert response.status_code == status.HTTP_200_OK

    def test_search_by_title(self, api_client):
        JobFactory(title="Python Developer")
        JobFactory(title="Graphic Designer")
        url = reverse("jobs:job-list-create")
        response = api_client.get(url, {"search": "Python"})
        assert response.status_code == status.HTTP_200_OK


@pytest.mark.django_db
class TestJobCreate:
    def test_employer_can_create_job(self, api_client, employer):
        api_client.force_authenticate(user=employer)
        category = CategoryFactory()
        url = reverse("jobs:job-list-create")
        data = {
            "title": "Django Developer",
            "description": "We need a Django dev.",
            "category_id": category.id,
            "location": "Johannesburg",
            "job_type": "full_time",
            "experience_level": "junior",
        }
        response = api_client.post(url, data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["title"] == "Django Developer"

    def test_job_seeker_cannot_create_job(self, api_client, job_seeker):
        api_client.force_authenticate(user=job_seeker)
        url = reverse("jobs:job-list-create")
        response = api_client.post(url, {"title": "Test"})
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_unauthenticated_cannot_create_job(self, api_client):
        url = reverse("jobs:job-list-create")
        response = api_client.post(url, {"title": "Test"})
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
class TestJobDetail:
    def test_anyone_can_view_job(self, api_client):
        job = JobFactory()
        url = reverse("jobs:job-detail", kwargs={"pk": job.pk})
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK

    def test_owner_can_update_job(self, api_client):
        job = JobFactory()
        api_client.force_authenticate(user=job.employer)
        url = reverse("jobs:job-detail", kwargs={"pk": job.pk})
        response = api_client.patch(url, {"title": "Updated Title"})
        assert response.status_code == status.HTTP_200_OK

    def test_non_owner_cannot_update_job(self, api_client):
        job = JobFactory()
        other_employer = EmployerFactory()
        api_client.force_authenticate(user=other_employer)
        url = reverse("jobs:job-detail", kwargs={"pk": job.pk})
        response = api_client.patch(url, {"title": "Hacked"})
        assert response.status_code == status.HTTP_403_FORBIDDEN
