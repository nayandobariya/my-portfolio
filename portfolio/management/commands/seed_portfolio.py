from django.core.management.base import BaseCommand

from portfolio.models import About, Experience, Project, Skill, SocialMediaLink
from portfolio.seed_data import ABOUT, EXPERIENCES, PROJECTS, SKILLS, SOCIAL


class Command(BaseCommand):
    help = "Insert verified portfolio content without overwriting existing rows."

    def handle(self, *args, **options):
        if not About.objects.exists():
            About.objects.create(**ABOUT)
            self.stdout.write(self.style.SUCCESS("Created About"))
        else:
            self.stdout.write("About already exists — skipped")

        for item in SKILLS:
            _, created = Skill.objects.get_or_create(name=item["name"], defaults=item)
            self.stdout.write(f"{'Created' if created else 'Kept'} skill: {item['name']}")

        for item in PROJECTS:
            _, created = Project.objects.get_or_create(slug=item["slug"], defaults=item)
            self.stdout.write(f"{'Created' if created else 'Kept'} project: {item['title']}")

        for item in EXPERIENCES:
            _, created = Experience.objects.get_or_create(
                title=item["title"],
                company=item["company"],
                defaults=item,
            )
            self.stdout.write(f"{'Created' if created else 'Kept'} experience: {item['title']}")

        for item in SOCIAL:
            _, created = SocialMediaLink.objects.get_or_create(
                platform=item["platform"],
                defaults=item,
            )
            self.stdout.write(f"{'Created' if created else 'Kept'} social: {item['platform']}")
