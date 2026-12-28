from io import StringIO
from unittest.mock import patch

from django.core.management import call_command
from django.test import TestCase

from market.models import User


class SuperuserSetupTests(TestCase):
    def test_builtin_createsuperuser_and_admin_login(self):
        with patch.dict("os.environ", {"DJANGO_SUPERUSER_PASSWORD": "Private-Setup-2026!"}):
            call_command(
                "createsuperuser",
                interactive=False,
                username="owner_setup",
                email="owner@example.test",
                display_name="مدیر سامانه",
                stdout=StringIO(),
            )
        user = User.objects.get(username="owner_setup")
        self.assertTrue(user.is_staff and user.is_superuser)
        self.assertEqual(user.display_name, "مدیر سامانه")
        self.assertTrue(self.client.login(username="owner_setup", password="Private-Setup-2026!"))
        self.assertEqual(self.client.get("/admin/").status_code, 200)
        self.assertEqual(self.client.get("/admin/market/category/add/").status_code, 200)
