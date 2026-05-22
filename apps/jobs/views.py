from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Job, Category
from .serializers import JobListSerializer, JobDetailSerializer, CategorySerializer
from .filters import JobFilter
from .permissions import IsEmployer, IsJobOwner


class CategoryListView(generics.ListAPIView):
    """List all job categories."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None


class JobListCreateView(generics.ListCreateAPIView):
    """List jobs (public) or create a new job (employer only)."""

    queryset = Job.objects.filter(is_active=True).select_related("employer", "category")
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = JobFilter
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "salary_min"]
    ordering = ["-created_at"]

    def get_serializer_class(self):
        if self.request.method == "POST":
            return JobDetailSerializer
        return JobListSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsEmployer()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(employer=self.request.user)


class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete a job listing."""

    queryset = Job.objects.select_related("employer", "category")
    serializer_class = JobDetailSerializer

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH", "DELETE"]:
            return [IsEmployer(), IsJobOwner()]
        return [permissions.AllowAny()]
