from django.contrib import admin
from .models import Job, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ["title", "employer", "category", "location", "experience_level", "is_active", "created_at"]
    list_filter = ["category", "experience_level", "job_type", "is_active"]
    search_fields = ["title", "description"]
