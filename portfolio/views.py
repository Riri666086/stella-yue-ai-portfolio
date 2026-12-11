from django.shortcuts import get_object_or_404, render
from .models import Project


def home(request):
    return render(request, "portfolio/home.html", {"featured_projects": Project.objects.all()[:3]})


def about(request):
    return render(request, "portfolio/about.html")


def projects(request):
    return render(request, "portfolio/projects.html", {"projects": Project.objects.all()})


def project_detail(request, slug):
    return render(request, "portfolio/project_detail.html", {"project": get_object_or_404(Project, slug=slug)})


def skills(request):
    return render(request, "portfolio/skills.html")


def resume(request):
    return render(request, "portfolio/resume.html")


def contact(request):
    return render(request, "portfolio/contact.html")
