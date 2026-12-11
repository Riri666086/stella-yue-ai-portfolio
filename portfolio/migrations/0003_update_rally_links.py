from django.db import migrations


def add_verified_links(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(slug="rally-league").update(
        demo_url="https://rally-league.onrender.com",
        github_url="https://github.com/Riri666086/rally-league",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0002_seed_projects")]
    operations = [migrations.RunPython(add_verified_links, migrations.RunPython.noop)]
