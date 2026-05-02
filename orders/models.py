from decimal import Decimal

from django.db import models


class Order(models.Model):
    class Status(models.TextChoices):
        NEW = "NEW", "New"
        ACCEPTED = "ACCEPTED", "Accepted"
        IN_PREPARATION = "IN_PREPARATION", "In preparation"
        READY = "READY", "Ready"
        OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY", "Out for delivery"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"
        ISSUE_REPORTED = "ISSUE_REPORTED", "Issue reported"

    FINAL_STATUSES = {Status.COMPLETED, Status.CANCELLED}
    STATUS_TRANSITIONS = {
        Status.NEW: {Status.ACCEPTED, Status.CANCELLED},
        Status.ACCEPTED: {Status.IN_PREPARATION, Status.CANCELLED},
        Status.IN_PREPARATION: {Status.READY, Status.ISSUE_REPORTED},
        Status.READY: {Status.OUT_FOR_DELIVERY, Status.COMPLETED},
        Status.OUT_FOR_DELIVERY: {Status.COMPLETED, Status.ISSUE_REPORTED},
        Status.ISSUE_REPORTED: {
            Status.IN_PREPARATION,
            Status.CANCELLED,
            Status.COMPLETED,
        },
        Status.COMPLETED: set(),
        Status.CANCELLED: set(),
    }

    restaurant = models.ForeignKey(
        "restaurants.Restaurant",
        on_delete=models.CASCADE,
        related_name="orders",
    )
    customer_name = models.CharField(max_length=150)
    customer_phone = models.CharField(max_length=30, blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.pk or 'new'} - {self.customer_name}"

    def calculate_total(self):
        total = sum(
            (item.unit_price * item.quantity for item in self.items.all()),
            Decimal("0.00"),
        )
        self.total_price = total
        return total

    def can_transition_to(self, new_status):
        return self.get_transition_error(new_status) is None

    def get_transition_error(self, new_status):
        valid_statuses = set(self.Status.values)
        if new_status not in valid_statuses:
            return "Unknown order status."
        if new_status == self.status:
            return None
        if self.status in self.FINAL_STATUSES:
            return (
                f"Order status '{self.get_status_display()}' is final and cannot change."
            )
        if new_status not in self.STATUS_TRANSITIONS.get(self.status, set()):
            return (
                f"Order status cannot move from '{self.get_status_display()}' "
                f"to '{self.Status(new_status).label}'."
            )
        return None


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    )
    menu_item = models.ForeignKey(
        "restaurants.MenuItem",
        on_delete=models.PROTECT,
    )
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name} (Order #{self.order_id})"
