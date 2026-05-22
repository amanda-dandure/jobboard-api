from rest_framework import serializers
from .models import Job, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]


class JobListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for list views."""

    category = CategorySerializer(read_only=True)
    employer_name = serializers.CharField(source="employer.company_name", read_only=True)
    application_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Job
        fields = [
            "id", "title", "employer_name", "category", "location",
            "job_type", "experience_level", "salary_min", "salary_max",
            "application_count", "created_at",
        ]


class JobDetailSerializer(serializers.ModelSerializer):
    """Full serializer for detail/create/update views."""

    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )
    employer_name = serializers.CharField(source="employer.company_name", read_only=True)
    application_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Job
        fields = [
            "id", "title", "description", "requirements",
            "employer_name", "category", "category_id",
            "location", "job_type", "experience_level",
            "salary_min", "salary_max", "is_active",
            "application_count", "created_at", "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate(self, attrs):
        salary_min = attrs.get("salary_min")
        salary_max = attrs.get("salary_max")
        if salary_min and salary_max and salary_min > salary_max:
            raise serializers.ValidationError("Minimum salary cannot exceed maximum.")
        return attrs
