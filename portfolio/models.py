from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=80)
    summary = models.CharField(max_length=280)
    business_problem = models.TextField()
    tools_used = models.TextField()
    key_features = models.TextField(help_text="One feature per line")
    contribution = models.TextField()
    challenge = models.TextField()
    learned = models.TextField()
    visual = models.CharField(max_length=240, blank=True)
    visual_alt = models.CharField(max_length=240, blank=True)
    demo_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    extra_content = models.TextField(blank=True)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title

    @property
    def feature_list(self):
        return [line.strip() for line in self.key_features.splitlines() if line.strip()]
