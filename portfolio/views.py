import logging
import time
from collections import OrderedDict

from django.conf import settings
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.sitemaps import Sitemap
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify
from django.views.decorators.http import require_GET, require_POST

from .forms import (
    AboutForm,
    BlogPostForm,
    ContactForm,
    ExperienceForm,
    ProjectForm,
    SkillForm,
    SocialMediaLinkForm,
)
from .models import (
    About,
    BlogPost,
    ContactMessage,
    Experience,
    Project,
    Skill,
    SocialMediaLink,
)

logger = logging.getLogger("portfolio")

SKILL_CATEGORY_ORDER = [
    "Frontend",
    "Backend",
    "Database",
    "Tools & DevOps",
    "AI / ML",
    "Testing & Fundamentals",
]


def _group_skills(skills):
    grouped = OrderedDict()
    for name in SKILL_CATEGORY_ORDER:
        grouped[name] = []
    for skill in skills:
        category = (skill.category or "Other").strip()
        # Normalize legacy labels cleanly for display
        if category.lower() in ("data", "databases"):
            category = "Database"
        elif category.lower() in ("tools", "devops"):
            category = "Tools & DevOps"
        grouped.setdefault(category, []).append(skill)
    return OrderedDict((k, v) for k, v in grouped.items() if v)


def _unique_blog_slug(title, exclude_pk=None):
    base = slugify(title)[:190] or "note"
    slug = base
    counter = 2
    qs = BlogPost.objects.all()
    if exclude_pk is not None:
        qs = qs.exclude(pk=exclude_pk)
    while qs.filter(slug=slug).exists():
        slug = f"{base}-{counter}"
        counter += 1
    return slug


def home(request):
    about = About.objects.first()
    skills = list(Skill.objects.all())
    grouped_skills = _group_skills(skills)
    featured_projects = list(Project.objects.filter(featured=True)[:6])
    if not featured_projects:
        featured_projects = list(Project.objects.all()[:6])

    total_projects = Project.objects.count()
    experiences = list(Experience.objects.filter(is_education=False))
    education = list(Experience.objects.filter(is_education=True))
    return render(
        request,
        "portfolio/home.html",
        {
            "about": about,
            "grouped_skills": grouped_skills,
            "projects": featured_projects,
            "total_projects": total_projects,
            "experiences": experiences,
            "education": education,
        },
    )


def about_view(request):
    about = About.objects.first()
    grouped_skills = _group_skills(Skill.objects.all())
    education = Experience.objects.filter(is_education=True)
    work = Experience.objects.filter(is_education=False)
    return render(
        request,
        "portfolio/about.html",
        {
            "about": about,
            "grouped_skills": grouped_skills,
            "education": education,
            "work": work,
        },
    )


def skills_view(request):
    skills = list(Skill.objects.all())
    grouped = _group_skills(skills)
    return render(
        request,
        "portfolio/skills.html",
        {"skills": skills, "grouped": grouped},
    )


def projects_view(request):
    projects = list(Project.objects.all())
    active_filter = (request.GET.get("category") or "all").strip().lower()
    allowed_filters = {"all", "saas", "full-stack", "ai-ml", "web-apps"}
    if active_filter not in allowed_filters:
        active_filter = "all"
    return render(
        request,
        "portfolio/projects.html",
        {
            "projects": projects,
            "active_filter": active_filter,
        },
    )


def project_detail_view(request, slug):
    project = get_object_or_404(Project, slug=slug)
    others = Project.objects.exclude(pk=project.pk)[:4]
    return render(
        request,
        "portfolio/project_detail.html",
        {"project": project, "others": others},
    )


def experience_view(request):
    work_experience = Experience.objects.filter(is_education=False)
    education = Experience.objects.filter(is_education=True)
    return render(
        request,
        "portfolio/experience.html",
        {"work_experience": work_experience, "education": education},
    )


def blog_view(request):
    published_posts = BlogPost.objects.filter(published=True)
    paginator = Paginator(published_posts, 6)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "portfolio/blog.html", {"page_obj": page_obj})


def blog_detail_view(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, published=True)
    return render(request, "portfolio/blog_detail.html", {"post": post})


def contact_view(request):
    if request.method == "POST":
        last_sent = request.session.get("last_contact_sent", 0)
        now = time.time()
        form = ContactForm(request.POST)
        if now - last_sent < 30:
            messages.error(
                request,
                "Please wait a few seconds before sending another message.",
            )
            return render(request, "portfolio/contact.html", {"form": form})
        if form.is_valid():
            msg = form.save()
            request.session["last_contact_sent"] = now
            # Send notification email only when an SMTP host is configured
            if getattr(settings, "EMAIL_HOST", ""):
                try:
                    send_mail(
                        subject=f"[Portfolio] {msg.subject}",
                        message=(
                            f"From: {msg.name} <{msg.email}>\n\n"
                            f"{msg.message}"
                        ),
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[settings.CONTACT_RECIPIENT_EMAIL],
                        fail_silently=False,
                    )
                except Exception:
                    logger.exception("Failed to send contact notification email")
            messages.success(
                request,
                "Thanks for reaching out! Your message has been received and I'll reply soon.",
            )
            return redirect("contact")
        messages.error(request, "Please check the highlighted fields and try again.")
    else:
        form = ContactForm()
    return render(request, "portfolio/contact.html", {"form": form})


def resume_view(request):
    about = About.objects.first()
    grouped_skills = _group_skills(Skill.objects.all())
    projects = Project.objects.all()
    work = Experience.objects.filter(is_education=False)
    education = Experience.objects.filter(is_education=True)
    return render(
        request,
        "portfolio/resume.html",
        {
            "about": about,
            "grouped_skills": grouped_skills,
            "projects": projects,
            "work": work,
            "education": education,
        },
    )


@require_GET
def robots_txt(request):
    sitemap_url = f"{settings.SITE_URL}/sitemap.xml" if settings.SITE_URL else request.build_absolute_uri("/sitemap.xml")
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /manage/",
        "Disallow: /admin/",
        f"Sitemap: {sitemap_url}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


class StaticSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return ["home", "about", "skills", "projects", "experience", "blog", "contact", "resume"]

    def location(self, item):
        return reverse(item)


class ProjectSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return Project.objects.all()

    def lastmod(self, obj):
        return obj.updated_at


class BlogSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.5

    def items(self):
        return BlogPost.objects.filter(published=True)

    def lastmod(self, obj):
        return obj.updated_at


def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("admin_dashboard")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("admin_dashboard")
        messages.error(request, "Invalid credentials or account is not staff.")
    return render(request, "portfolio/admin/login.html")


@require_POST
def admin_logout(request):
    logout(request)
    return redirect("admin_login")


@staff_member_required(login_url="admin_login")
def admin_dashboard(request):
    stats = {
        "total_projects": Project.objects.count(),
        "total_skills": Skill.objects.count(),
        "total_experiences": Experience.objects.count(),
        "total_blog_posts": BlogPost.objects.count(),
        "unread_messages": ContactMessage.objects.filter(is_read=False).count(),
        "total_social_links": SocialMediaLink.objects.count(),
    }
    return render(request, "portfolio/admin/dashboard.html", {"stats": stats})


@staff_member_required(login_url="admin_login")
def admin_about_list(request):
    about = About.objects.first()
    return render(request, "portfolio/admin/about_list.html", {"about": about})


@staff_member_required(login_url="admin_login")
def admin_about_create(request):
    if request.method == "POST":
        form = AboutForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "About section created successfully!")
            return redirect("admin_about_list")
    else:
        form = AboutForm()
    return render(request, "portfolio/admin/about_form.html", {"form": form})


@staff_member_required(login_url="admin_login")
def admin_about_update(request, pk):
    about = get_object_or_404(About, pk=pk)
    if request.method == "POST":
        form = AboutForm(request.POST, request.FILES, instance=about)
        if form.is_valid():
            form.save()
            messages.success(request, "About section updated successfully!")
            return redirect("admin_about_list")
    else:
        form = AboutForm(instance=about)
    return render(request, "portfolio/admin/about_form.html", {"form": form, "about": about})


@staff_member_required(login_url="admin_login")
@require_POST
def admin_about_delete(request, pk):
    about = get_object_or_404(About, pk=pk)
    about.delete()
    messages.success(request, "About section deleted successfully!")
    return redirect("admin_about_list")


@staff_member_required(login_url="admin_login")
def admin_skills_list(request):
    skills = Skill.objects.all()
    return render(request, "portfolio/admin/skills_list.html", {"skills": skills})


@staff_member_required(login_url="admin_login")
def admin_skills_create(request):
    if request.method == "POST":
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Skill created successfully!")
            return redirect("admin_skills_list")
    else:
        form = SkillForm()
    return render(request, "portfolio/admin/skills_form.html", {"form": form})


@staff_member_required(login_url="admin_login")
def admin_skills_update(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == "POST":
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, "Skill updated successfully!")
            return redirect("admin_skills_list")
    else:
        form = SkillForm(instance=skill)
    return render(request, "portfolio/admin/skills_form.html", {"form": form, "skill": skill})


@staff_member_required(login_url="admin_login")
@require_POST
def admin_skills_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    skill.delete()
    messages.success(request, "Skill deleted successfully!")
    return redirect("admin_skills_list")


@staff_member_required(login_url="admin_login")
def admin_projects_list(request):
    projects = Project.objects.all()
    return render(request, "portfolio/admin/projects_list.html", {"projects": projects})


@staff_member_required(login_url="admin_login")
def admin_projects_create(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Project created successfully!")
            return redirect("admin_projects_list")
    else:
        form = ProjectForm()
    return render(request, "portfolio/admin/projects_form.html", {"form": form})


@staff_member_required(login_url="admin_login")
def admin_projects_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, "Project updated successfully!")
            return redirect("admin_projects_list")
    else:
        form = ProjectForm(instance=project)
    return render(request, "portfolio/admin/projects_form.html", {"form": form, "project": project})


@staff_member_required(login_url="admin_login")
@require_POST
def admin_projects_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    project.delete()
    messages.success(request, "Project deleted successfully!")
    return redirect("admin_projects_list")


@staff_member_required(login_url="admin_login")
def admin_experience_list(request):
    experiences = Experience.objects.all()
    return render(request, "portfolio/admin/experience_list.html", {"experiences": experiences})


@staff_member_required(login_url="admin_login")
def admin_experience_create(request):
    if request.method == "POST":
        form = ExperienceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Experience created successfully!")
            return redirect("admin_experience_list")
    else:
        form = ExperienceForm()
    return render(request, "portfolio/admin/experience_form.html", {"form": form})


@staff_member_required(login_url="admin_login")
def admin_experience_update(request, pk):
    experience = get_object_or_404(Experience, pk=pk)
    if request.method == "POST":
        form = ExperienceForm(request.POST, instance=experience)
        if form.is_valid():
            form.save()
            messages.success(request, "Experience updated successfully!")
            return redirect("admin_experience_list")
    else:
        form = ExperienceForm(instance=experience)
    return render(
        request, "portfolio/admin/experience_form.html", {"form": form, "experience": experience}
    )


@staff_member_required(login_url="admin_login")
@require_POST
def admin_experience_delete(request, pk):
    experience = get_object_or_404(Experience, pk=pk)
    experience.delete()
    messages.success(request, "Experience deleted successfully!")
    return redirect("admin_experience_list")


@staff_member_required(login_url="admin_login")
def admin_blog_list(request):
    posts = BlogPost.objects.all()
    return render(request, "portfolio/admin/blog_list.html", {"posts": posts})


@staff_member_required(login_url="admin_login")
def admin_blog_create(request):
    if request.method == "POST":
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = _unique_blog_slug(post.title)
            if post.published:
                post.published_at = timezone.now()
            post.save()
            messages.success(request, "Blog post created successfully!")
            return redirect("admin_blog_list")
    else:
        form = BlogPostForm()
    return render(request, "portfolio/admin/blog_form.html", {"form": form})


@staff_member_required(login_url="admin_login")
def admin_blog_update(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    if request.method == "POST":
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = _unique_blog_slug(post.title, exclude_pk=post.pk)
            if post.published and not post.published_at:
                post.published_at = timezone.now()
            post.save()
            messages.success(request, "Blog post updated successfully!")
            return redirect("admin_blog_list")
    else:
        form = BlogPostForm(instance=post)
    return render(request, "portfolio/admin/blog_form.html", {"form": form, "post": post})


@staff_member_required(login_url="admin_login")
@require_POST
def admin_blog_delete(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    post.delete()
    messages.success(request, "Blog post deleted successfully!")
    return redirect("admin_blog_list")


@staff_member_required(login_url="admin_login")
def admin_messages_list(request):
    contact_messages = ContactMessage.objects.all()
    return render(
        request,
        "portfolio/admin/messages_list.html",
        {"contact_messages": contact_messages},
    )


@staff_member_required(login_url="admin_login")
def admin_messages_detail(request, pk):
    message = get_object_or_404(ContactMessage, pk=pk)
    if not message.is_read:
        message.is_read = True
        message.save(update_fields=["is_read"])
    return render(request, "portfolio/admin/messages_detail.html", {"contact_message": message})


@staff_member_required(login_url="admin_login")
@require_POST
def admin_messages_delete(request, pk):
    message = get_object_or_404(ContactMessage, pk=pk)
    message.delete()
    messages.success(request, "Message deleted successfully!")
    return redirect("admin_messages_list")


@staff_member_required(login_url="admin_login")
def admin_social_media_list(request):
    social_links = SocialMediaLink.objects.all()
    return render(request, "portfolio/admin/social_media_list.html", {"social_links": social_links})


@staff_member_required(login_url="admin_login")
def admin_social_media_create(request):
    if request.method == "POST":
        form = SocialMediaLinkForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Social media link created successfully!")
            return redirect("admin_social_media_list")
    else:
        form = SocialMediaLinkForm()
    return render(request, "portfolio/admin/social_media_form.html", {"form": form})


@staff_member_required(login_url="admin_login")
def admin_social_media_update(request, pk):
    social_link = get_object_or_404(SocialMediaLink, pk=pk)
    if request.method == "POST":
        form = SocialMediaLinkForm(request.POST, instance=social_link)
        if form.is_valid():
            form.save()
            messages.success(request, "Social media link updated successfully!")
            return redirect("admin_social_media_list")
    else:
        form = SocialMediaLinkForm(instance=social_link)
    return render(
        request,
        "portfolio/admin/social_media_form.html",
        {"form": form, "social_link": social_link},
    )


@staff_member_required(login_url="admin_login")
@require_POST
def admin_social_media_delete(request, pk):
    social_link = get_object_or_404(SocialMediaLink, pk=pk)
    social_link.delete()
    messages.success(request, "Social media link deleted successfully!")
    return redirect("admin_social_media_list")
