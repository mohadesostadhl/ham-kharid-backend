from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from market.models import Category, Product, User
from market.tests.test_market import fixtures


class SellerAdminTests(TestCase):
    def setUp(self):
        self.seller, self.buyer, self.product, self.campaign = fixtures()
        self.other = User.objects.create_user(
            "other_brand", password="Other-Brand-2026!", role="seller"
        )

    def test_seller_login_without_staff_and_private_models_hidden(self):
        login = reverse("admin:login")
        response = self.client.post(
            login, {"username": "seller", "password": "Strong-Test-2026!", "next": "/admin/"}
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.get("/admin/").status_code, 200)
        for model in ("user", "wallettransaction"):
            self.assertEqual(
                self.client.get(reverse(f"admin:market_{model}_changelist")).status_code, 403
            )
        self.seller.refresh_from_db()
        self.assertFalse(self.seller.is_staff)

    def test_other_seller_cannot_view_or_change_product_or_campaign(self):
        self.client.force_login(self.other)
        for model, obj in (("product", self.product), ("campaign", self.campaign)):
            response = self.client.get(reverse(f"admin:market_{model}_change", args=[obj.pk]))
            self.assertIn(response.status_code, (302, 403, 404))
            listing = self.client.get(reverse(f"admin:market_{model}_changelist"))
            self.assertEqual(listing.status_code, 200)
            self.assertNotContains(listing, obj.name if model == "product" else obj.title)

    def test_seller_can_add_category_and_own_product_without_choosing_owner(self):
        self.client.force_login(self.seller)
        response = self.client.post(
            reverse("admin:market_category_add"), {"name": "جدید", "slug": "new"}
        )
        self.assertEqual(response.status_code, 302)
        category = Category.objects.get(slug="new")
        response = self.client.post(
            reverse("admin:market_product_add"),
            {
                "name": "کالای فروشنده",
                "category": category.pk,
                "retail_price": 100000,
                "unit": "عدد",
                "visual": "coffee",
                "description": "شرح کالا",
                "seller": self.other.pk,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Product.objects.get(name="کالای فروشنده").seller, self.seller)

    def test_seller_cannot_choose_other_product_in_campaign(self):
        self.client.force_login(self.other)
        response = self.client.post(
            reverse("admin:market_campaign_add"),
            {
                "product": self.product.pk,
                "sale_mode": "festival",
                "title": "invalid",
                "group_price": 70000,
                "min_quantity": 1,
                "capacity": 10,
                "buyer_limit": 2,
                "deadline_0": "2030-01-01",
                "deadline_1": "12:00:00",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["adminform"].form.errors)

    def test_category_creation_api_requires_seller(self):
        client = APIClient()
        payload = {"name": "دسته آزمون", "slug": "category-test"}
        self.assertEqual(client.post("/api/categories/", payload).status_code, 403)
        client.force_authenticate(self.buyer)
        self.assertEqual(client.post("/api/categories/", payload).status_code, 400)
        client.force_authenticate(self.seller)
        self.assertEqual(client.post("/api/categories/", payload).status_code, 201)
        self.assertEqual(client.post("/api/categories/", payload).status_code, 400)
