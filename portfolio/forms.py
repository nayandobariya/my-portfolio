from django import forms
from django.core.exceptions import ValidationError

from .models import (
    About,
    BlogPost,
    ContactMessage,
    Experience,
    Project,
    Skill,
    SocialMediaLink,
)

MAX_IMAGE_SIZE_MB = 5
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp", "image/avif"}


def _validate_image_upload(image):
    if not image:
        return image
    content_type = getattr(image, "content_type", None)
    if content_type and content_type not in ALLOWED_IMAGE_TYPES:
        raise ValidationError("Please upload a JPG, PNG, WebP, or AVIF image.")
    if image.size > MAX_IMAGE_SIZE_MB * 1024 * 1024:
        raise ValidationError(f"Image size must be under {MAX_IMAGE_SIZE_MB} MB.")
    return image


class ContactForm(forms.ModelForm):
    # Honeypot field — hidden from real users; bots typically fill it.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "tabindex": "-1",
                "autocomplete": "off",
                "aria-hidden": "true",
                "class": "hp-field",
            }
        ),
    )

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "field-input",
                    "placeholder": "Your full name",
                    "autocomplete": "name",
                    "required": True,
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "field-input",
                    "placeholder": "you@company.com",
                    "autocomplete": "email",
                    "required": True,
                }
            ),
            "subject": forms.TextInput(
                attrs={
                    "class": "field-input",
                    "placeholder": "Project inquiry, role opportunity, or question",
                    "required": True,
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "class": "field-input",
                    "placeholder": "Share a brief overview of what you're building or looking for.",
                    "rows": 5,
                    "required": True,
                }
            ),
        }

    def clean_name(self):
        name = (self.cleaned_data.get("name") or "").strip()
        if len(name) < 2:
            raise ValidationError("Please enter your full name.")
        return name

    def clean_subject(self):
        subject = (self.cleaned_data.get("subject") or "").strip()
        if len(subject) < 3:
            raise ValidationError("Please add a short subject line.")
        return subject

    def clean_message(self):
        message = (self.cleaned_data.get("message") or "").strip()
        if len(message) < 12:
            raise ValidationError("Please write a slightly longer message (at least 12 characters).")
        return message

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise ValidationError("Spam detected.")
        return ""


class AboutForm(forms.ModelForm):
    class Meta:
        model = About
        fields = ["title", "description", "profile_image"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
            "profile_image": forms.FileInput(attrs={"class": "form-control", "accept": "image/*"}),
        }

    def clean_profile_image(self):
        return _validate_image_upload(self.cleaned_data.get("profile_image"))


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ["name", "category", "level", "order", "featured"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Frontend, Backend, Database, Tools & DevOps",
                }
            ),
            "level": forms.NumberInput(
                attrs={"class": "form-control", "min": 1, "max": 100, "value": 80}
            ),
            "order": forms.NumberInput(attrs={"class": "form-control", "min": 0}),
            "featured": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "title",
            "slug",
            "description",
            "highlights",
            "image",
            "url",
            "github_url",
            "technologies",
            "role",
            "category",
            "status",
            "order",
            "featured",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "slug": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "highlights": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
            "image": forms.FileInput(attrs={"class": "form-control", "accept": "image/*"}),
            "url": forms.URLInput(attrs={"class": "form-control"}),
            "github_url": forms.URLInput(attrs={"class": "form-control"}),
            "technologies": forms.TextInput(attrs={"class": "form-control"}),
            "role": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.TextInput(attrs={"class": "form-control"}),
            "status": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Live / In Development / Completed"}
            ),
            "order": forms.NumberInput(attrs={"class": "form-control", "min": 0}),
            "featured": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def clean_image(self):
        return _validate_image_upload(self.cleaned_data.get("image"))


class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = [
            "title",
            "company",
            "description",
            "start_date",
            "end_date",
            "period_label",
            "is_current",
            "is_education",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "company": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "start_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "end_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "period_label": forms.TextInput(attrs={"class": "form-control"}),
            "is_current": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_education": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "content", "excerpt", "image", "published"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "content": forms.Textarea(attrs={"class": "form-control", "rows": 10}),
            "excerpt": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "image": forms.FileInput(attrs={"class": "form-control", "accept": "image/*"}),
            "published": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def clean_image(self):
        return _validate_image_upload(self.cleaned_data.get("image"))


class SocialMediaLinkForm(forms.ModelForm):
    class Meta:
        model = SocialMediaLink
        fields = ["platform", "username"]
        widgets = {
            "platform": forms.Select(attrs={"class": "form-control"}),
            "username": forms.TextInput(attrs={"class": "form-control"}),
        }
