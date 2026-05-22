from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from apps.jobs.models import Job
from apps.jobs.permissions import IsEmployer, IsJobSeeker
from .models import Application
from .serializers import ApplicationCreateSerializer, ApplicationListSerializer, ApplicationStatusSerializer
from .tasks import send_application_received_email, send_status_update_email


class ApplyToJobView(generics.CreateAPIView):
    """Job seeker applies to a specific job."""

    serializer_class = ApplicationCreateSerializer
    permission_classes = [IsJobSeeker]

    def perform_create(self, serializer):
        job = get_object_or_404(Job, pk=self.kwargs["job_pk"], is_active=True)
        application = serializer.save(applicant=self.request.user, job=job)
        send_application_received_email.delay(application.id)


class ApplicationListView(generics.ListAPIView):
    """
    List applications.
    - Job seekers see their own applications.
    - Employers see applications to their posted jobs.
    """

    serializer_class = ApplicationListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_employer:
            return Application.objects.filter(
                job__employer=user
            ).select_related("job", "applicant")
        return Application.objects.filter(
            applicant=user
        ).select_related("job", "applicant")


class ApplicationStatusUpdateView(generics.UpdateAPIView):
    """Employer updates an application's status."""

    serializer_class = ApplicationStatusSerializer
    permission_classes = [IsEmployer]
    http_method_names = ["patch"]

    def get_queryset(self):
        return Application.objects.filter(job__employer=self.request.user)

    def perform_update(self, serializer):
        application = serializer.save()
        send_status_update_email.delay(application.id)
