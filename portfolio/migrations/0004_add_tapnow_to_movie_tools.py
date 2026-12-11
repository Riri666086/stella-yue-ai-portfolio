from django.db import migrations


def add_tapnow(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(slug="the-fifth-signal").update(
        tools_used="TapNow for creative production, generative AI prompt design, cinematic scene planning, and Canva for text and title cards; the exact TapNow production steps are not further documented."
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0003_update_rally_links")]
    operations = [migrations.RunPython(add_tapnow, migrations.RunPython.noop)]
