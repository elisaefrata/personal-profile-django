from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Profile, Project


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "profession", "email")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "tech_stack", "created_at", "is_published")
    list_filter = ("is_published", "created_at")
