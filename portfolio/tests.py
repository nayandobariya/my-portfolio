from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Project, Skill


class PortfolioSiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_portfolio", verbosity=0)
        User = get_user_model()
        cls.staff = User.objects.create_superuser(
            username="admin_test",
            email="admin@example.com",
            password="StrongTestPassword123!",
        )

    def test_seed_populates_expected_projects_and_skills(self):
        self.assertGreaterEqual(Project.objects.count(), 10)
        self.assertGreaterEqual(Skill.objects.count(), 35)
        self.assertTrue(Project.objects.filter(slug="woodix").exists())
        self.assertTrue(Project.objects.filter(slug="woodix-ai-sales-agent").exists())
        self.assertTrue(Project.objects.filter(slug="naynet-job-portal").exists())
        self.assertTrue(
            Project.objects.filter(slug="handicraft-business-management-software").exists()
        )
        self.assertTrue(Project.objects.filter(slug="developer-portfolio").exists())
        self.assertEqual(
            Project.objects.get(slug="naynat-technologies").url,
            "https://naynat.vercel.app/",
        )
        self.assertEqual(
            Project.objects.get(slug="paper-submission-system").url,
            "https://pss-using-python-django-2.onrender.com",
        )
        self.assertEqual(
            Project.objects.get(slug="developer-portfolio").url,
            "https://my-portfolio7cwty.onrender.com",
        )
        self.assertEqual(
            Project.objects.get(slug="developer-portfolio").github_url,
            "https://github.com/nayandobariya/my-portfolio",
        )

    def test_resume_page_and_pdf_download_reference(self):
        resp = self.client.get(reverse("resume"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Nayan_Dobariya_Resume.pdf")
        self.assertContains(resp, "i Vision Infotech")
        self.assertContains(resp, "LJKU")

    def test_public_pages_return_200_without_broken_asset_refs(self):
        urls = [
            reverse("home"),
            reverse("about"),
            reverse("skills"),
            reverse("projects"),
            reverse("experience"),
            reverse("blog"),
            reverse("contact"),
            reverse("resume"),
            reverse("robots"),
            reverse("sitemap"),
        ]
        for url in urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f"Failed for {url}")
            body = resp.content.decode("utf-8", errors="ignore")
            self.assertNotIn("nayan.jpg", body, f"Broken nayan.jpg reference on {url}")
            self.assertNotIn("via.placeholder.com", body, f"External placeholder on {url}")

    def test_project_detail_and_filter(self):
        project = Project.objects.get(slug="woodix")
        resp = self.client.get(project.get_absolute_url())
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "https://www.woodix.software")

        missing = self.client.get(reverse("project_detail", kwargs={"slug": "does-not-exist"}))
        self.assertEqual(missing.status_code, 404)

        filtered = self.client.get(reverse("projects") + "?category=saas")
        self.assertEqual(filtered.status_code, 200)
        self.assertEqual(filtered.context["active_filter"], "saas")

    def test_contact_form_valid_and_honeypot_protection(self):
        url = reverse("contact")
        valid = self.client.post(
            url,
            {
                "name": "Recruiter Name",
                "email": "recruiter@example.com",
                "subject": "Backend Developer Role",
                "message": "We would love to discuss an engineering opportunity with you.",
                "website": "",
            },
            follow=True,
        )
        self.assertEqual(valid.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)

        # Fresh client to avoid session rate-limit and test honeypot spam check
        spam_client = self.client_class()
        spam = spam_client.post(
            url,
            {
                "name": "Bot",
                "email": "bot@example.com",
                "subject": "Buy links",
                "message": "Automated spam message with lots of characters.",
                "website": "https://spam.example.com",
            },
        )
        self.assertEqual(spam.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_admin_auth_and_post_only_delete(self):
        resp = self.client.get(reverse("admin_dashboard"))
        self.assertEqual(resp.status_code, 302)

        self.client.force_login(self.staff)
        dash = self.client.get(reverse("admin_dashboard"))
        self.assertEqual(dash.status_code, 200)

        msg = ContactMessage.objects.create(
            name="Test",
            email="test@example.com",
            subject="Hello",
            message="Testing admin messages list rendering.",
        )
        msg_list = self.client.get(reverse("admin_messages_list"))
        self.assertEqual(msg_list.status_code, 200)
        self.assertContains(msg_list, "Testing" if False else "Hello")

        # GET on delete must not succeed (405 Method Not Allowed)
        get_del = self.client.get(reverse("admin_messages_delete", kwargs={"pk": msg.pk}))
        self.assertEqual(get_del.status_code, 405)
        self.assertTrue(ContactMessage.objects.filter(pk=msg.pk).exists())

        # POST deletes cleanly
        post_del = self.client.post(reverse("admin_messages_delete", kwargs={"pk": msg.pk}))
        self.assertEqual(post_del.status_code, 302)
        self.assertFalse(ContactMessage.objects.filter(pk=msg.pk).exists())
