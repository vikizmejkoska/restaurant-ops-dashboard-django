from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand

from orders.models import Order, OrderItem
from restaurants.models import MenuItem, Restaurant
from tickets.models import SupportTicket
from users.permissions import ADMIN_GROUP, RESTAURANT_MANAGER_GROUP, SUPPORT_AGENT_GROUP


class Command(BaseCommand):
    help = "Seed demo data for the Restaurant Ops Dashboard project."

    def handle(self, *args, **options):
        admin_group = self.ensure_group(ADMIN_GROUP)
        manager_group = self.ensure_group(RESTAURANT_MANAGER_GROUP)
        support_group = self.ensure_group(SUPPORT_AGENT_GROUP)

        self.ensure_user(
            username="admin_user",
            password="admin12345",
            group=admin_group,
            is_staff=True,
            is_superuser=True,
        )
        self.ensure_user(
            username="manager_user",
            password="manager12345",
            group=manager_group,
            is_staff=False,
            is_superuser=False,
        )
        self.ensure_user(
            username="support_user",
            password="support12345",
            group=support_group,
            is_staff=False,
            is_superuser=False,
        )

        downtown_pizza, _ = Restaurant.objects.update_or_create(
            name="Downtown Pizza",
            defaults={
                "address": "45 Center Plaza",
                "phone": "+38970000010",
                "is_active": True,
            },
        )
        riverside_grill, _ = Restaurant.objects.update_or_create(
            name="Riverside Grill",
            defaults={
                "address": "88 River Road",
                "phone": "+38970000011",
                "is_active": True,
            },
        )

        margherita, _ = MenuItem.objects.update_or_create(
            restaurant=downtown_pizza,
            name="Margherita Pizza",
            defaults={
                "category": "PIZZA",
                "description": "Tomato sauce, mozzarella, and basil",
                "price": "11.50",
                "preparation_time": 12,
                "is_available": True,
            },
        )
        pepperoni, _ = MenuItem.objects.update_or_create(
            restaurant=downtown_pizza,
            name="Pepperoni Pizza",
            defaults={
                "category": "PIZZA",
                "description": "Pepperoni, mozzarella, and tomato sauce",
                "price": "13.00",
                "preparation_time": 14,
                "is_available": True,
            },
        )
        cola, _ = MenuItem.objects.update_or_create(
            restaurant=downtown_pizza,
            name="Cola",
            defaults={
                "category": "DRINK",
                "description": "Chilled soft drink",
                "price": "2.50",
                "preparation_time": 1,
                "is_available": True,
            },
        )
        burger, _ = MenuItem.objects.update_or_create(
            restaurant=riverside_grill,
            name="Classic Burger",
            defaults={
                "category": "SIDE",
                "description": "Beef burger with fries",
                "price": "9.50",
                "preparation_time": 10,
                "is_available": True,
            },
        )
        lemonade, _ = MenuItem.objects.update_or_create(
            restaurant=riverside_grill,
            name="Lemonade",
            defaults={
                "category": "DRINK",
                "description": "Fresh homemade lemonade",
                "price": "3.00",
                "preparation_time": 2,
                "is_available": True,
            },
        )

        order_1, _ = Order.objects.update_or_create(
            restaurant=downtown_pizza,
            customer_name="John Carter",
            notes="Seed demo order 1",
            defaults={
                "customer_phone": "+38970000100",
                "status": Order.Status.COMPLETED,
                "total_price": "0.00",
            },
        )
        order_2, _ = Order.objects.update_or_create(
            restaurant=riverside_grill,
            customer_name="Sara Blake",
            notes="Seed demo order 2",
            defaults={
                "customer_phone": "+38970000101",
                "status": Order.Status.IN_PREPARATION,
                "total_price": "0.00",
            },
        )
        order_3, _ = Order.objects.update_or_create(
            restaurant=downtown_pizza,
            customer_name="Mike Stone",
            notes="Seed demo order 3",
            defaults={
                "customer_phone": "+38970000102",
                "status": Order.Status.CANCELLED,
                "total_price": "0.00",
            },
        )

        self.upsert_order_item(order_1, margherita, 2)
        self.upsert_order_item(order_1, cola, 2)
        self.upsert_order_item(order_2, burger, 1)
        self.upsert_order_item(order_2, lemonade, 2)
        self.upsert_order_item(order_3, pepperoni, 1)

        self.refresh_total(order_1)
        self.refresh_total(order_2)
        self.refresh_total(order_3)

        SupportTicket.objects.update_or_create(
            restaurant=downtown_pizza,
            issue_type="Late delivery",
            description="Seed ticket: customer reported a delayed delivery.",
            defaults={
                "order": order_1,
                "priority": SupportTicket.Priority.URGENT,
                "status": SupportTicket.Status.OPEN,
                "internal_notes": "Follow up with the delivery team.",
            },
        )
        SupportTicket.objects.update_or_create(
            restaurant=riverside_grill,
            issue_type="Incorrect item",
            description="Seed ticket: customer received the wrong drink.",
            defaults={
                "order": order_2,
                "priority": SupportTicket.Priority.MEDIUM,
                "status": SupportTicket.Status.IN_PROGRESS,
                "internal_notes": "Offer replacement or refund.",
            },
        )

        self.stdout.write(
            self.style.SUCCESS("Demo data, groups, and demo users seeded successfully.")
        )

    def ensure_group(self, name):
        group, _ = Group.objects.get_or_create(name=name)
        return group

    def ensure_user(self, username, password, group, is_staff, is_superuser):
        user, _ = User.objects.get_or_create(username=username)
        user.is_staff = is_staff
        user.is_superuser = is_superuser
        user.is_active = True
        user.set_password(password)
        user.save()
        user.groups.set([group])
        return user

    def upsert_order_item(self, order, menu_item, quantity):
        OrderItem.objects.update_or_create(
            order=order,
            menu_item=menu_item,
            defaults={
                "quantity": quantity,
                "unit_price": menu_item.price,
            },
        )

    def refresh_total(self, order):
        order.calculate_total()
        order.save()
