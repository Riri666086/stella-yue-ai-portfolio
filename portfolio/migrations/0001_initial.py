from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(
        name="Project",
        fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=160)), ("slug", models.SlugField(unique=True)),
            ("category", models.CharField(max_length=80)), ("summary", models.CharField(max_length=280)),
            ("business_problem", models.TextField()), ("tools_used", models.TextField()),
            ("key_features", models.TextField(help_text="One feature per line")), ("contribution", models.TextField()),
            ("challenge", models.TextField()), ("learned", models.TextField()),
            ("visual", models.CharField(blank=True, max_length=240)), ("visual_alt", models.CharField(blank=True, max_length=240)),
            ("demo_url", models.URLField(blank=True)), ("github_url", models.URLField(blank=True)),
            ("display_order", models.PositiveIntegerField(default=0)), ("extra_content", models.TextField(blank=True)),
        ], options={"ordering": ["display_order", "title"]},
    )]
