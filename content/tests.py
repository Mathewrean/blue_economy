from django.test import TestCase
from django.urls import reverse


class FreshDatabaseSmokeTests(TestCase):
    def test_root_redirects_to_home_and_renders(self):
        response = self.client.get(reverse("home"), follow=True)
        self.assertRedirects(response, reverse("content:home"))
        self.assertTemplateUsed(response, "content/home.html")

    def test_catch_list_renders_without_sample_data(self):
        response = self.client.get(reverse("fishing:catch_list"))
        self.assertEqual(response.status_code, 200)
