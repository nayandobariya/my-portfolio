from django.core.management.base import BaseCommand

from portfolio.models import About, Experience, Project, Skill, SocialMediaLink
from portfolio.seed_data import ABOUT, EXPERIENCES, PROJECTS, SKILLS, SOCIAL


class Command(BaseCommand):
    help = "Insert verified portfolio content and sync missing links/details without overwriting custom edits."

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
            project, created = Project.objects.get_or_create(slug=item["slug"], defaults=item)
            if not created:
                updated_fields = []
                if not project.url and item.get("url"):
                    project.url = item["url"]
                    updated_fields.append("url")
                if not project.github_url and item.get("github_url"):
                    project.github_url = item["github_url"]
                    updated_fields.append("github_url")
                if updated_fields:
                    project.save(update_fields=updated_fields)
                    self.stdout.write(
                        f"Updated links ({', '.join(updated_fields)}) for project: {item['title']}"
                    )
                    continue
            self.stdout.write(f"{'Created' if created else 'Kept'} project: {item['title']}")

        for item in EXPERIENCES:
            # Upgrade placeholder legacy rows when exact verified resume info is available
            if item["title"] == "Software Developer" and "i Vision Infotech" in item["company"]:
                legacy = Experience.objects.filter(
                    title="Software Development Intern",
                    company__in=["Internship", "Software Development Internship"],
                ).first()
                if legacy and not Experience.objects.filter(
                    title=item["title"], company=item["company"]
                ).exists():
                    for k, v in item.items():
                        setattr(legacy, k, v)
                    legacy.save()
                    self.stdout.write(f"Updated legacy internship row to: {item['company']}")
                    continue

            if item["title"] == "Independent SaaS Product Developer" and "NayNat Technologies" in item["company"]:
                legacy_nn = Experience.objects.filter(
                    title=item["title"],
                    company="NayNat Technologies",
                ).first()
                if legacy_nn and not Experience.objects.filter(
                    title=item["title"], company=item["company"]
                ).exists():
                    for k, v in item.items():
                        setattr(legacy_nn, k, v)
                    legacy_nn.save()
                    self.stdout.write(f"Updated NayNat experience row: {item['company']}")
                    continue

            if item["is_education"] and "BCA" in item["title"]:
                legacy_bca = Experience.objects.filter(
                    title=item["title"],
                    company__in=["Undergraduate study", "Undergraduate Degree"],
                ).first()
                if legacy_bca and not Experience.objects.filter(
                    title=item["title"], company=item["company"]
                ).exists():
                    for k, v in item.items():
                        setattr(legacy_bca, k, v)
                    legacy_bca.save()
                    self.stdout.write(f"Updated BCA education row: {item['company']}")
                    continue
                if legacy_bca and Experience.objects.filter(
                    title=item["title"], company=item["company"]
                ).exists():
                    legacy_bca.delete()
                    self.stdout.write("Removed duplicate placeholder BCA row")
                    continue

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
