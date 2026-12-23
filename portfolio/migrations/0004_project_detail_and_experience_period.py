from django.db import migrations, models
from django.utils.text import slugify


def fill_slugs(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    used = set()
    for project in Project.objects.all():
        base = slugify(project.slug or project.title) or f"project-{project.pk}"
        slug = base
        n = 2
        while slug in used:
            slug = f"{base}-{n}"
            n += 1
        used.add(slug)
        project.slug = slug
        project.save(update_fields=["slug"])


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0003_alter_project_options_alter_skill_options_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="project",
            name="slug",
            field=models.SlugField(blank=True, max_length=220),
        ),
        migrations.AddField(
            model_name="project",
            name="highlights",
            field=models.TextField(blank=True, help_text="One highlight per line"),
        ),
        migrations.AddField(
            model_name="project",
            name="role",
            field=models.CharField(blank=True, max_length=160),
        ),
        migrations.AddField(
            model_name="project",
            name="category",
            field=models.CharField(blank=True, max_length=80),
        ),
        migrations.AddField(
            model_name="project",
            name="status",
            field=models.CharField(blank=True, max_length=80),
        ),
        migrations.AddField(
            model_name="experience",
            name="period_label",
            field=models.CharField(
                blank=True,
                help_text="Shown when exact dates are not available, e.g. Currently pursuing",
                max_length=120,
            ),
        ),
        migrations.AlterField(
            model_name="experience",
            name="start_date",
            field=models.DateField(blank=True, null=True),
        ),
        migrations.RunPython(fill_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="project",
            name="slug",
            field=models.SlugField(blank=True, max_length=220, unique=True),
        ),
    ]
