from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user with employer/seeker role separation."""

    class Role(models.TextChoices):
        EMPLOYER = "employer", "Employer"
        JOB_SEEKER = "job_seeker", "Job Seeker"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.JOB_SEEKER)
    company_name = models.CharField(max_length=255, blank=True, help_text="Required for employers")
    phone = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True, max_length=500)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"

    @property
    def is_employer(self):
        return self.role == self.Role.EMPLOYER

    @property
    def is_job_seeker(self):
        return self.role == self.Role.JOB_SEEKER
