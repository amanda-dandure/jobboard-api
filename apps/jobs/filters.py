import django_filters
from .models import Job


class JobFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name="category__slug")
    location = django_filters.CharFilter(lookup_expr="icontains")
    min_salary = django_filters.NumberFilter(field_name="salary_min", lookup_expr="gte")
    max_salary = django_filters.NumberFilter(field_name="salary_max", lookup_expr="lte")
    experience = django_filters.ChoiceFilter(
        field_name="experience_level", choices=Job.ExperienceLevel.choices
    )
    job_type = django_filters.ChoiceFilter(choices=Job.JobType.choices)

    class Meta:
        model = Job
        fields = ["category", "location", "experience", "job_type"]
