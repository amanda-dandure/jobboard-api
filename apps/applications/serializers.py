from rest_framework import serializers
from .models import Application


class ApplicationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ["id", "job", "cover_letter", "cv", "status", "created_at"]
        read_only_fields = ["id", "job", "status", "created_at"]


class ApplicationListSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(source="job.title", read_only=True)
    applicant_name = serializers.CharField(source="applicant.get_full_name", read_only=True)
    applicant_email = serializers.EmailField(source="applicant.email", read_only=True)

    class Meta:
        model = Application
        fields = [
            "id", "job", "job_title", "applicant_name", "applicant_email",
            "cover_letter", "cv", "status", "created_at", "updated_at",
        ]


class ApplicationStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ["id", "status", "updated_at"]
        read_only_fields = ["id", "updated_at"]
