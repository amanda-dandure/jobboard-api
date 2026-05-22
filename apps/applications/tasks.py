from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_application_received_email(application_id):
    """Notify the employer when a new application is received."""
    from .models import Application

    application = Application.objects.select_related("job__employer", "applicant").get(id=application_id)
    employer = application.job.employer

    send_mail(
        subject=f"New application for {application.job.title}",
        message=(
            f"Hi {employer.first_name},\n\n"
            f"{application.applicant.get_full_name()} has applied for "
            f'"{application.job.title}".\n\n'
            f"Log in to review the application."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, "DEFAULT_FROM_EMAIL") else None,
        recipient_list=[employer.email],
        fail_silently=True,
    )


@shared_task
def send_status_update_email(application_id):
    """Notify the applicant when their application status changes."""
    from .models import Application

    application = Application.objects.select_related("job", "applicant").get(id=application_id)
    applicant = application.applicant

    send_mail(
        subject=f"Application update: {application.job.title}",
        message=(
            f"Hi {applicant.first_name},\n\n"
            f'Your application for "{application.job.title}" has been updated '
            f"to: {application.get_status_display()}.\n\n"
            f"Log in to view details."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, "DEFAULT_FROM_EMAIL") else None,
        recipient_list=[applicant.email],
        fail_silently=True,
    )
