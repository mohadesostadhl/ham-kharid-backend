from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from market.models import Campaign, Order
from market.services import reserve
from market.tests.test_market import fixtures


class CheckoutTests(TestCase):
    def test_owner_finalizes_expired_festival_and_ships_order(self):
        seller, buyer, product, campaign = fixtures()
        campaign.sale_mode = "festival"
        campaign.save()
        reserve(campaign.pk, buyer, 1)
        client = APIClient()
        url = f"/api/campaigns/{campaign.pk}/finalize/"
        client.force_authenticate(buyer)
        self.assertEqual(client.post(url).status_code, 400)
        client.force_authenticate(seller)
        self.assertEqual(client.post(url).status_code, 400)
        Campaign.objects.filter(pk=campaign.pk).update(deadline=timezone.now())
        self.assertEqual(client.post(url).status_code, 200)
        self.assertEqual(client.post(url).status_code, 200)
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.get()
        self.assertEqual(
            client.post(f"/api/orders/{order.pk}/status/", {"status": "shipped"}).status_code, 200
        )
        client.force_authenticate(buyer)
        self.assertEqual(client.get("/api/orders/").data[0]["status"], "shipped")
