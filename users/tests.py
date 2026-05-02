from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from .permissions import ADMIN_GROUP, RESTAURANT_MANAGER_GROUP, SUPPORT_AGENT_GROUP


class AuthenticationAndRoleTests(TestCase):
    def setUp(self):
        self.admin_group = Group.objects.create(name=ADMIN_GROUP)
        self.manager_group = Group.objects.create(name=RESTAURANT_MANAGER_GROUP)
        self.support_group = Group.objects.create(name=SUPPORT_AGENT_GROUP)

        self.manager_user = User.objects.create_user(
            username="manager_user",
            password="manager12345",
        )
        self.manager_user.groups.add(self.manager_group)

        self.support_user = User.objects.create_user(
            username="support_user",
            password="support12345",
        )
        self.support_user.groups.add(self.support_group)

    def test_unauthenticated_user_redirected_from_dashboard_to_login(self):
        response = self.client.get(reverse("dashboard"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('dashboard')}",
        )

    def test_manager_can_access_restaurants_page(self):
        self.client.login(username="manager_user", password="manager12345")

        response = self.client.get(reverse("restaurant-web-list"))

        self.assertEqual(response.status_code, 200)

    def test_support_agent_can_access_tickets_page(self):
        self.client.login(username="support_user", password="support12345")

        response = self.client.get(reverse("ticket-web-list"))

        self.assertEqual(response.status_code, 200)

    def test_support_agent_cannot_access_restaurant_create_page(self):
        self.client.login(username="support_user", password="support12345")

        response = self.client.get(reverse("restaurant-create"))

        self.assertEqual(response.status_code, 403)
        self.assertContains(response, "Access denied", status_code=403)

    def test_manager_cannot_access_ticket_create_page(self):
        self.client.login(username="manager_user", password="manager12345")

        response = self.client.get(reverse("ticket-create"))

        self.assertEqual(response.status_code, 403)
        self.assertContains(response, "Access denied", status_code=403)

    def test_api_docs_page_loads(self):
        response = self.client.get(reverse("api-docs"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "API Documentation")
