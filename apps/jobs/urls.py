from django.urls import path
from .views import JobListCreateView, JobDetailView, CategoryListView
from apps.applications.views import ApplyToJobView

app_name = "jobs"

urlpatterns = [
    path("", JobListCreateView.as_view(), name="job-list-create"),
    path("categories/", CategoryListView.as_view(), name="category-list"),
    path("<int:pk>/", JobDetailView.as_view(), name="job-detail"),
    path("<int:job_pk>/apply/", ApplyToJobView.as_view(), name="apply-to-job"),
]
