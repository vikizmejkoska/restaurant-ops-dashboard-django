from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView
from rest_framework import generics
from rest_framework.permissions import AllowAny

from config.mixins import DeleteMessageMixin
from .forms import MenuItemForm, RestaurantForm
from .models import MenuItem, Restaurant
from .serializers import MenuItemSerializer, RestaurantSerializer
from users.permissions import (
    RoleRequiredMixin,
    can_access_menu_items,
    can_access_restaurants,
    can_delete_menu_items,
    can_delete_restaurants,
    can_manage_menu_items,
    can_manage_restaurants,
    role_required,
)


@role_required(
    can_access_restaurants,
    message="You do not have permission to view restaurants.",
)
def restaurant_list_view(request):
    query = request.GET.get("q", "").strip()
    restaurants = Restaurant.objects.all()

    if query:
        restaurants = restaurants.filter(
            Q(name__icontains=query)
            | Q(address__icontains=query)
            | Q(phone__icontains=query)
        )

    return render(
        request,
        "restaurants/restaurant_list.html",
        {
            "restaurants": restaurants,
            "query": query,
        },
    )


@role_required(
    can_access_menu_items,
    message="You do not have permission to view menu items.",
)
def menu_item_list_view(request):
    query = request.GET.get("q", "").strip()
    selected_category = request.GET.get("category", "").strip()
    selected_available = request.GET.get("available", "").strip().lower()
    menu_items = MenuItem.objects.select_related("restaurant")

    if query:
        menu_items = menu_items.filter(
            Q(name__icontains=query) | Q(restaurant__name__icontains=query)
        )
    if selected_category:
        menu_items = menu_items.filter(category=selected_category)
    if selected_available == "true":
        menu_items = menu_items.filter(is_available=True)
    elif selected_available == "false":
        menu_items = menu_items.filter(is_available=False)

    return render(
        request,
        "restaurants/menu_item_list.html",
        {
            "menu_items": menu_items,
            "query": query,
            "category_choices": MenuItem.CATEGORY_CHOICES,
            "selected_category": selected_category,
            "selected_available": selected_available,
        },
    )


class RestaurantCreateView(RoleRequiredMixin, SuccessMessageMixin, CreateView):
    model = Restaurant
    form_class = RestaurantForm
    template_name = "form.html"
    success_url = reverse_lazy("restaurant-web-list")
    success_message = "Restaurant created successfully."
    allowed_role_checks = (can_manage_restaurants,)
    permission_denied_message = "You do not have permission to create restaurants."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Create Restaurant",
                "page_subtitle": "Add a new restaurant to the operations dashboard.",
                "submit_label": "Create Restaurant",
                "cancel_url": reverse_lazy("restaurant-web-list"),
            }
        )
        return context


class RestaurantUpdateView(RoleRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Restaurant
    form_class = RestaurantForm
    template_name = "form.html"
    success_url = reverse_lazy("restaurant-web-list")
    success_message = "Restaurant updated successfully."
    allowed_role_checks = (can_manage_restaurants,)
    permission_denied_message = "You do not have permission to edit restaurants."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Edit Restaurant",
                "page_subtitle": "Update restaurant details.",
                "submit_label": "Save Changes",
                "cancel_url": reverse_lazy("restaurant-web-list"),
            }
        )
        return context


class RestaurantDeleteView(RoleRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Restaurant
    template_name = "confirm_delete.html"
    success_url = reverse_lazy("restaurant-web-list")
    success_message = "Restaurant deleted successfully."
    allowed_role_checks = (can_delete_restaurants,)
    permission_denied_message = "You do not have permission to delete restaurants."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Delete Restaurant",
                "page_subtitle": "This action will permanently remove the restaurant.",
                "cancel_url": reverse_lazy("restaurant-web-list"),
                "delete_label": "Delete Restaurant",
                "object_label": self.object.name,
            }
        )
        return context


class MenuItemCreateView(RoleRequiredMixin, SuccessMessageMixin, CreateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = "form.html"
    success_url = reverse_lazy("menu-item-web-list")
    success_message = "Menu item created successfully."
    allowed_role_checks = (can_manage_menu_items,)
    permission_denied_message = "You do not have permission to create menu items."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Create Menu Item",
                "page_subtitle": "Add a menu item for one of your restaurants.",
                "submit_label": "Create Menu Item",
                "cancel_url": reverse_lazy("menu-item-web-list"),
            }
        )
        return context


class MenuItemUpdateView(RoleRequiredMixin, SuccessMessageMixin, UpdateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = "form.html"
    success_url = reverse_lazy("menu-item-web-list")
    success_message = "Menu item updated successfully."
    allowed_role_checks = (can_manage_menu_items,)
    permission_denied_message = "You do not have permission to edit menu items."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Edit Menu Item",
                "page_subtitle": "Update menu item details.",
                "submit_label": "Save Changes",
                "cancel_url": reverse_lazy("menu-item-web-list"),
            }
        )
        return context


class MenuItemDeleteView(RoleRequiredMixin, DeleteMessageMixin, DeleteView):
    model = MenuItem
    template_name = "confirm_delete.html"
    success_url = reverse_lazy("menu-item-web-list")
    success_message = "Menu item deleted successfully."
    protected_error_message = (
        "This menu item cannot be deleted because it is used by existing order items."
    )
    allowed_role_checks = (can_delete_menu_items,)
    permission_denied_message = "You do not have permission to delete menu items."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Delete Menu Item",
                "page_subtitle": "This action will permanently remove the menu item.",
                "cancel_url": reverse_lazy("menu-item-web-list"),
                "delete_label": "Delete Menu Item",
                "object_label": self.object.name,
            }
        )
        return context


class RestaurantListCreateView(generics.ListCreateAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [AllowAny]


class RestaurantDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [AllowAny]


class MenuItemListCreateView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.select_related("restaurant")
    serializer_class = MenuItemSerializer
    permission_classes = [AllowAny]


class MenuItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.select_related("restaurant")
    serializer_class = MenuItemSerializer
    permission_classes = [AllowAny]
