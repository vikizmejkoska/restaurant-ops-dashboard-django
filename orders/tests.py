from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from restaurants.models import MenuItem, Restaurant

from .models import Order, OrderItem


class OrderModelTests(TestCase):
    def setUp(self):
        self.restaurant = Restaurant.objects.create(
            name="Downtown Pizza",
            address="45 Center Plaza",
            phone="+38970000002",
        )
        self.menu_item = MenuItem.objects.create(
            restaurant=self.restaurant,
            name="Margherita Pizza",
            category="PIZZA",
            description="Tomato, mozzarella, basil",
            price=Decimal("10.00"),
            preparation_time=12,
        )

    def test_order_calculate_total(self):
        order = Order.objects.create(
            restaurant=self.restaurant,
            customer_name="John Doe",
            customer_phone="+38970000003",
        )
        OrderItem.objects.create(
            order=order,
            menu_item=self.menu_item,
            quantity=2,
            unit_price=Decimal("10.00"),
        )
        OrderItem.objects.create(
            order=order,
            menu_item=self.menu_item,
            quantity=1,
            unit_price=Decimal("4.50"),
        )

        total = order.calculate_total()

        self.assertEqual(total, Decimal("24.50"))
        self.assertEqual(order.total_price, Decimal("24.50"))

    def test_completed_order_is_final(self):
        order = Order.objects.create(
            restaurant=self.restaurant,
            customer_name="Jane Doe",
            status=Order.Status.COMPLETED,
        )

        self.assertFalse(order.can_transition_to(Order.Status.ACCEPTED))
        self.assertTrue(order.can_transition_to(Order.Status.COMPLETED))

    def test_cancelled_order_is_final(self):
        order = Order.objects.create(
            restaurant=self.restaurant,
            customer_name="Alex Doe",
            status=Order.Status.CANCELLED,
        )

        self.assertFalse(order.can_transition_to(Order.Status.NEW))
        self.assertTrue(order.can_transition_to(Order.Status.CANCELLED))

    def test_valid_order_status_transition(self):
        order = Order.objects.create(
            restaurant=self.restaurant,
            customer_name="Taylor Doe",
            status=Order.Status.NEW,
        )

        self.assertTrue(order.can_transition_to(Order.Status.ACCEPTED))
        self.assertIsNone(order.get_transition_error(Order.Status.ACCEPTED))

    def test_invalid_order_status_transition(self):
        order = Order.objects.create(
            restaurant=self.restaurant,
            customer_name="Jamie Doe",
            status=Order.Status.NEW,
        )

        self.assertFalse(order.can_transition_to(Order.Status.READY))
        self.assertEqual(
            order.get_transition_error(Order.Status.READY),
            "Order status cannot move from 'New' to 'Ready'.",
        )

    def test_api_invalid_status_transition_returns_400(self):
        order = Order.objects.create(
            restaurant=self.restaurant,
            customer_name="Morgan Doe",
            status=Order.Status.NEW,
        )

        response = self.client.patch(
            reverse("order-status-update", args=[order.pk]),
            data='{"status":"READY"}',
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["status"][0],
            "Order status cannot move from 'New' to 'Ready'.",
        )
