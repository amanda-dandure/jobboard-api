from django.urls import path
from .views import ApplyToJobView, ApplicationListView, ApplicationStatusUpdateView

app_name = "applications"

urlpatterns = [
    path("", ApplicationListView.as_view(), name="application-list"),
    path("<int:pk>/status/", ApplicationStatusUpdateView.as_view(), name="application-status"),
]

# The apply endpoint is mounted under jobs - added here for reference:
# path("jobs/<int:job_pk>/apply/", ApplyToJobView.as_view(), name="apply-to-job")
