from django.shortcuts import render
from .models import Profile, Project


def landing_page(request):
    profile = Profile.objects.first()
    projects = Project.objects.filter(is_published=True).order_by("-created_at")
    context = {
        "profile": profile,
        "projects": projects,
    }
    return render(request, "core/landing.html", context)
