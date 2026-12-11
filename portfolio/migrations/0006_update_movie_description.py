from django.db import migrations


def update_movie_description(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(slug="the-fifth-signal").update(
        extra_content="The trailer can be watched below. The verified premise connects four signals and a dangerous fifth signal to an underground research facility. TapNow is identified as part of the creative production process, and Canva is confirmed for manually created text and title cards."
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0005_restore_job_thumbnail")]
    operations = [migrations.RunPython(update_movie_description, migrations.RunPython.noop)]
