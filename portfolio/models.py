from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class About(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    profile_image = models.ImageField(upload_to="profile/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Skill(models.Model):
    name = models.CharField(max_length=100)
    level = models.IntegerField(help_text="Skill level from 1 to 100")
    category = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    featured = models.BooleanField(default=False, help_text="Show in featured section")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=220, blank=True)
    description = models.TextField()
    highlights = models.TextField(
        blank=True,
        help_text="One highlight per line",
    )
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    technologies = models.CharField(max_length=500, help_text="Comma-separated technologies")
    role = models.CharField(max_length=160, blank=True)
    category = models.CharField(max_length=80, blank=True)
    status = models.CharField(max_length=80, blank=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    featured = models.BooleanField(default=False, help_text="Show in featured section")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:210] or "project"
            slug = base
            counter = 2
            while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("project_detail", kwargs={"slug": self.slug})

    @property
    def tech_list(self):
        return [item.strip() for item in self.technologies.split(",") if item.strip()]

    @property
    def highlight_list(self):
        return [line.strip() for line in self.highlights.splitlines() if line.strip()]

    @property
    def initials(self):
        words = [w for w in (self.title or "P").replace("/", " ").split() if w]
        if len(words) >= 2:
            return (words[0][0] + words[1][0]).upper()
        return (self.title or "P")[:2].upper()

    @property
    def initial(self):
        return (self.title or "P")[:1].upper()

    @property
    def filter_slugs(self):
        """Return normalized filter keys matching the UI tabs."""
        haystack = f"{self.category} {self.technologies} {self.title}".lower()
        tags = []
        if any(k in haystack for k in ("saas", "erp", "multi-tenant", "subscription")):
            tags.append("saas")
        if any(k in haystack for k in ("ai", "ml", "gemini", "resume match", "sales agent", "recommendation")):
            tags.append("ai-ml")
        if any(k in haystack for k in ("full-stack", "full stack", "react", "vue", "node", "django", "rest api")):
            tags.append("full-stack")
        if any(k in haystack for k in ("web app", "portal", "system", "management", "appointment", "company", "site")):
            tags.append("web-apps")
        if not tags:
            tags.append("web-apps")
        return " ".join(dict.fromkeys(tags))

    @property
    def status_tone(self):
        s = (self.status or "").strip().lower()
        if s.startswith("live"):
            return "live"
        if "development" in s or "progress" in s:
            return "dev"
        if "completed" in s or "group project" in s or "assessment" in s:
            return "done"
        return "neutral"

    @property
    def visual_variant(self):
        """Deterministic visual theme index (0-5) for CSS project cover art."""
        slug_map = {
            "woodix": "v-amber",
            "woodix-ai-sales-agent": "v-cyan",
            "naynet-job-portal": "v-indigo",
            "naynet-ai-job-portal": "v-indigo",
            "handicraft-business-management-software": "v-emerald",
            "naynat-tracker": "v-violet",
            "paper-submission-system": "v-slate",
            "resume-matcher-api": "v-cyan",
            "doctor-appointment-management": "v-emerald",
            "naynat-technologies": "v-amber",
            "developer-portfolio": "v-violet",
        }
        return slug_map.get(self.slug, "v-slate")


class Experience(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    description = models.TextField()
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    period_label = models.CharField(
        max_length=120,
        blank=True,
        help_text="Shown when exact dates are not available, e.g. Currently pursuing",
    )
    is_current = models.BooleanField(default=False)
    is_education = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_current", "-start_date", "title"]

    def __str__(self):
        return f"{self.title} at {self.company}"

    def display_period(self):
        if self.period_label:
            return self.period_label
        start = self.start_date.strftime("%b %Y") if self.start_date else ""
        if self.is_current:
            end = "Present"
        elif self.end_date:
            end = self.end_date.strftime("%b %Y")
        else:
            end = ""
        if start and end:
            return f"{start} — {end}"
        return start or end or ""


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    excerpt = models.TextField(blank=True)
    image = models.ImageField(upload_to="blog/", blank=True, null=True)
    published = models.BooleanField(default=False)
    published_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at", "-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("blog_detail", kwargs={"slug": self.slug})


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Message from {self.name}: {self.subject}"


class SocialMediaLink(models.Model):
    PLATFORM_CHOICES = [
        ("facebook", "Facebook"),
        ("instagram", "Instagram"),
        ("linkedin", "LinkedIn"),
        ("twitter", "Twitter"),
        ("github", "GitHub"),
        ("youtube", "YouTube"),
    ]
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    username = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.platform} - {self.username}"

    def get_profile_url(self):
        urls = {
            "facebook": f"https://www.facebook.com/{self.username}",
            "instagram": f"https://www.instagram.com/{self.username}",
            "linkedin": f"https://www.linkedin.com/in/{self.username}",
            "twitter": f"https://twitter.com/{self.username}",
            "github": f"https://github.com/{self.username}",
            "youtube": f"https://www.youtube.com/{self.username}",
        }
        return urls.get(self.platform, "#")
