from django.contrib.auth.models import Group, User
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import MenuItem, Restaurant
from users.permissions import RESTAURANT_MANAGER_GROUP


class RestaurantModelTests(TestCase):
    def setUp(self):
        self.manager_group = Group.objects.create(name=RESTAURANT_MANAGER_GROUP)
        self.manager_user = User.objects.create_user(
            username="manager_user",
            password="manager12345",
        )
        self.manager_user.groups.add(self.manager_group)

    def test_create_restaurant(self):
        restaurant = Restaurant.objects.create(
            name="Central Kitchen",
            address="123 Main Street",
            phone="+38970000001",
        )

        self.assertEqual(Restaurant.objects.count(), 1)
        self.assertEqual(str(restaurant), "Central Kitchen")
        self.assertTrue(restaurant.is_active)

    def test_create_menu_item(self):
        restaurant = Restaurant.objects.create(
            name="Central Kitchen",
            address="123 Main Street",
            phone="+38970000001",
        )

        menu_item = MenuItem.objects.create(
            restaurant=restaurant,
            name="Pepperoni Pizza",
            category="PIZZA",
            description="Classic pepperoni pizza",
            price=Decimal("12.50"),
            preparation_time=15,
        )

        self.assertEqual(MenuItem.objects.count(), 1)
        self.assertEqual(menu_item.restaurant, restaurant)
        self.assertEqual(str(menu_item), "Pepperoni Pizza - Central Kitchen")

    def test_restaurant_search_page_works(self):
        Restaurant.objects.create(
            name="Central Kitchen",
            address="123 Main Street",
            phone="+38970000001",
        )
        Restaurant.objects.create(
            name="Riverside Grill",
            address="88 River Road",
            phone="+38970000002",
        )
        self.client.login(username="manager_user", password="manager12345")

        response = self.client.get(reverse("restaurant-web-list"), {"q": "river"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Riverside Grill")
        self.assertNotContains(response, "Central Kitchen")

    def test_menu_category_filter_works(self):
        restaurant = Restaurant.objects.create(
            name="Central Kitchen",
            address="123 Main Street",
            phone="+38970000001",
        )
        MenuItem.objects.create(
            restaurant=restaurant,
            name="Pepperoni Pizza",
            category="PIZZA",
            price=Decimal("12.50"),
            preparation_time=15,
        )
        MenuItem.objects.create(
            restaurant=restaurant,
            name="Orange Juice",
            category="DRINK",
            price=Decimal("3.50"),
            preparation_time=2,
        )
        self.client.login(username="manager_user", password="manager12345")

        response = self.client.get(reverse("menu-item-web-list"), {"category": "PIZZA"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Pepperoni Pizza")
        self.assertNotContains(response, "Orange Juice")
