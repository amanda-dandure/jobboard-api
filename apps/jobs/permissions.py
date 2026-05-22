from rest_framework.permissions import BasePermission


class IsEmployer(BasePermission):
    """Only employers can create/edit jobs."""

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_employer


class IsJobOwner(BasePermission):
    """Only the employer who posted the job can modify it."""

    def has_object_permission(self, request, view, obj):
        return obj.employer == request.user


class IsJobSeeker(BasePermission):
    """Only job seekers can apply."""

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_job_seeker
