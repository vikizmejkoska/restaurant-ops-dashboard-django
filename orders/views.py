from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView
from rest_framework import generics
from rest_framework.permissions import AllowAny

from config.mixins import DeleteMessageMixin
from .forms import OrderForm, OrderStatusForm
from .models import Order
from .serializers import OrderSerializer, OrderStatusUpdateSerializer
from restaurants.models import Restaurant
from users.permissions import (
    RoleRequiredMixin,
    can_access_orders,
    can_delete_orders,
    can_manage_orders,
    can_update_order_status,
    role_required,
)


@role_required(
    can_access_orders,
    message="You do not have permission to view orders.",
)
def order_list_view(request):
    query = request.GET.get("q", "").strip()
    orders = Order.objects.select_related("restaurant")
    selected_status = request.GET.get("status", "")
    selected_restaurant = request.GET.get("restaurant", "").strip()

    if selected_status:
        orders = orders.filter(status=selected_status)
    if query:
        orders = orders.filter(
            Q(customer_name__icontains=query)
            | Q(customer_phone__icontains=query)
            | Q(restaurant__name__icontains=query)
        )
    if selected_restaurant:
        orders = orders.filter(restaurant_id=selected_restaurant)

    context = {
        "orders": orders,
        "status_choices": Order.Status.choices,
        "selected_status": selected_status,
        "query": query,
        "restaurants": Restaurant.objects.all(),
        "selected_restaurant": selected_restaurant,
    }
    return render(request, "orders/order_list.html", context)


class OrderCreateView(RoleRequiredMixin, SuccessMessageMixin, CreateView):
    model = Order
    form_class = OrderForm
    template_name = "form.html"
    success_url = reverse_lazy("order-web-list")
    success_message = "Order created successfully."
    allowed_role_checks = (can_manage_orders,)
    permission_denied_message = "You do not have permission to create orders."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Create Order",
                "page_subtitle": "Create a new order using the basic order fields.",
                "submit_label": "Create Order",
                "cancel_url": reverse_lazy("order-web-list"),
            }
        )
        return context


class OrderUpdateView(RoleRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Order
    form_class = OrderForm
    template_name = "form.html"
    success_url = reverse_lazy("order-web-list")
    success_message = "Order updated successfully."
    allowed_role_checks = (can_manage_orders,)
    permission_denied_message = "You do not have permission to edit orders."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Edit Order",
                "page_subtitle": "Update the order's basic fields.",
                "submit_label": "Save Changes",
                "cancel_url": reverse_lazy("order-web-list"),
            }
        )
        return context


class OrderDeleteView(RoleRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Order
    template_name = "confirm_delete.html"
    success_url = reverse_lazy("order-web-list")
    success_message = "Order deleted successfully."
    allowed_role_checks = (can_delete_orders,)
    permission_denied_message = "You do not have permission to delete orders."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Delete Order",
                "page_subtitle": "This action will permanently remove the order.",
                "cancel_url": reverse_lazy("order-web-list"),
                "delete_label": "Delete Order",
                "object_label": f"Order #{self.object.pk}",
            }
        )
        return context


class OrderStatusUpdateView(RoleRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Order
    form_class = OrderStatusForm
    template_name = "form.html"
    success_url = reverse_lazy("order-web-list")
    success_message = "Order status updated successfully."
    allowed_role_checks = (can_update_order_status,)
    permission_denied_message = "You do not have permission to update order status."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Update Order Status",
                "page_subtitle": f"Change the status for Order #{self.object.pk}.",
                "submit_label": "Update Status",
                "cancel_url": reverse_lazy("order-web-list"),
            }
        )
        return context

    def form_invalid(self, form):
        error_message = form.errors.get("status", [None])[0]
        if error_message:
            messages.error(self.request, error_message)
        return super().form_invalid(form)


class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.select_related("restaurant").prefetch_related("items__menu_item")
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]


class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.select_related("restaurant").prefetch_related("items__menu_item")
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]


class OrderStatusApiUpdateView(generics.UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusUpdateSerializer
    permission_classes = [AllowAny]
