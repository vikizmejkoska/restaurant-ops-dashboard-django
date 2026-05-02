from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from restaurants.models import Restaurant

from .models import SupportTicket
from users.permissions import SUPPORT_AGENT_GROUP


class SupportTicketModelTests(TestCase):
    def setUp(self):
        self.support_group = Group.objects.create(name=SUPPORT_AGENT_GROUP)
        self.support_user = User.objects.create_user(
            username="support_user",
            password="support12345",
        )
        self.support_user.groups.add(self.support_group)

    def test_create_support_ticket(self):
        restaurant = Restaurant.objects.create(
            name="Central Kitchen",
            address="123 Main Street",
            phone="+38970000001",
        )

        ticket = SupportTicket.objects.create(
            restaurant=restaurant,
            issue_type="Late delivery",
            description="Customer reported a delayed order delivery.",
            priority=SupportTicket.Priority.HIGH,
        )

        self.assertEqual(SupportTicket.objects.count(), 1)
        self.assertEqual(ticket.status, SupportTicket.Status.OPEN)
        self.assertEqual(str(ticket), f"Ticket #{ticket.pk} - Late delivery")

    def test_tickets_priority_filter_works(self):
        restaurant = Restaurant.objects.create(
            name="Central Kitchen",
            address="123 Main Street",
            phone="+38970000001",
        )
        SupportTicket.objects.create(
            restaurant=restaurant,
            issue_type="Late delivery",
            description="Delivery arrived late.",
            priority=SupportTicket.Priority.URGENT,
        )
        SupportTicket.objects.create(
            restaurant=restaurant,
            issue_type="Missing drink",
            description="Drink was missing from the order.",
            priority=SupportTicket.Priority.MEDIUM,
        )
        self.client.login(username="support_user", password="support12345")

        response = self.client.get(reverse("ticket-web-list"), {"priority": "URGENT"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Late delivery")
        self.assertNotContains(response, "Missing drink")
