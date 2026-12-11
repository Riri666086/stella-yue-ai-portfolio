from django.db import migrations


def restore_job_thumbnail(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(slug="job-search-agent").update(
        visual="images/job-workflow-page-3-1.jpeg",
        visual_alt="LangChain Job Search Agent execution evidence",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0004_add_tapnow_to_movie_tools")]
    operations = [migrations.RunPython(restore_job_thumbnail, migrations.RunPython.noop)]
