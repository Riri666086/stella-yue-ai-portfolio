from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "display_order")
    list_editable = ("display_order",)
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "summary", "tools_used")
