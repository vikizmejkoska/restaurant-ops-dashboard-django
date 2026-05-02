from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import AccessMixin
from django.shortcuts import render

ADMIN_GROUP = "Admin"
RESTAURANT_MANAGER_GROUP = "Restaurant Manager"
SUPPORT_AGENT_GROUP = "Support Agent"


def is_admin(user):
    return user.is_authenticated and (
        user.is_superuser or user.groups.filter(name=ADMIN_GROUP).exists()
    )


def is_restaurant_manager(user):
    return user.is_authenticated and user.groups.filter(
        name=RESTAURANT_MANAGER_GROUP
    ).exists()


def is_support_agent(user):
    return user.is_authenticated and user.groups.filter(
        name=SUPPORT_AGENT_GROUP
    ).exists()


def can_access_dashboard(user):
    return is_admin(user) or is_restaurant_manager(user) or is_support_agent(user)


def can_access_restaurants(user):
    return is_admin(user) or is_restaurant_manager(user)


def can_manage_restaurants(user):
    return can_access_restaurants(user)


def can_delete_restaurants(user):
    return is_admin(user)


def can_access_menu_items(user):
    return is_admin(user) or is_restaurant_manager(user)


def can_manage_menu_items(user):
    return can_access_menu_items(user)


def can_delete_menu_items(user):
    return is_admin(user)


def can_access_orders(user):
    return is_admin(user) or is_restaurant_manager(user) or is_support_agent(user)


def can_manage_orders(user):
    return is_admin(user) or is_restaurant_manager(user)


def can_delete_orders(user):
    return is_admin(user)


def can_update_order_status(user):
    return can_manage_orders(user)


def can_access_tickets(user):
    return is_admin(user) or is_restaurant_manager(user) or is_support_agent(user)


def can_manage_tickets(user):
    return is_admin(user) or is_support_agent(user)


def can_delete_tickets(user):
    return is_admin(user)


def can_update_ticket_status(user):
    return can_manage_tickets(user)


def get_denied_redirect_name(user, preferred="dashboard"):
    if preferred == "dashboard" and not can_access_dashboard(user):
        return "home"
    return preferred


def render_forbidden_response(request, message):
    back_url_name = "dashboard" if can_access_dashboard(request.user) else "home"
    back_label = "Back to dashboard" if back_url_name == "dashboard" else "Back to home"
    return render(
        request,
        "403.html",
        {
            "permission_message": message,
            "back_url_name": back_url_name,
            "back_label": back_label,
        },
        status=403,
    )


def role_required(*role_checks, redirect_name="dashboard", message=None):
    default_message = message or "You do not have permission to access that page."

    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if any(check(request.user) for check in role_checks):
                return view_func(request, *args, **kwargs)
            return render_forbidden_response(request, default_message)

        return _wrapped_view

    return decorator


class RoleRequiredMixin(AccessMixin):
    allowed_role_checks = ()
    permission_denied_message = "You do not have permission to access that page."
    permission_denied_redirect_name = "dashboard"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not any(check(request.user) for check in self.allowed_role_checks):
            return render_forbidden_response(request, self.permission_denied_message)
        return super().dispatch(request, *args, **kwargs)
