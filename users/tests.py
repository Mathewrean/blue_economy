from io import StringIO
from unittest.mock import patch

from django.conf import settings

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings


class DemoSeederSafetyTests(TestCase):
    @override_settings(DEBUG=False)
    def test_refuses_nondevelopment_seed(self):
        with self.assertRaisesMessage(CommandError, "DEBUG=True"):
            call_command("setup_sample_data", "--confirm-dev")
        self.assertFalse(get_user_model().objects.exists())

    @override_settings(DEBUG=True)
    def test_requires_explicit_confirmation(self):
        with self.assertRaisesMessage(CommandError, "--confirm-dev"):
            call_command("setup_sample_data")
        self.assertFalse(get_user_model().objects.exists())

    @override_settings(DEBUG=True)
    def test_refuses_non_sqlite_database(self):
        production_database = {"ENGINE": "django.db.backends.postgresql"}
        with patch.dict(settings.DATABASES, default=production_database):
            with self.assertRaisesMessage(CommandError, "local SQLite"):
                call_command("setup_sample_data", "--confirm-dev")
        self.assertFalse(get_user_model().objects.exists())

    @override_settings(DEBUG=True)
    def test_demo_creates_no_login_passwords_or_privileged_accounts(self):
        call_command(
            "setup_sample_data", "--confirm-dev", "--users", "6",
            "--catches", "0", "--posts", "0", "--educational", "0", stdout=StringIO()
        )
        users = get_user_model().objects.all()
        self.assertEqual(users.count(), 6)
        self.assertFalse(users.filter(is_superuser=True).exists())
        self.assertFalse(users.filter(is_staff=True).exists())
        self.assertTrue(all(not user.has_usable_password() for user in users))
