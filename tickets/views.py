from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView
from rest_framework import generics
from rest_framework.permissions import AllowAny

from config.mixins import DeleteMessageMixin
from .forms import SupportTicketForm, SupportTicketStatusForm
from .models import SupportTicket
from .serializers import SupportTicketSerializer, SupportTicketStatusUpdateSerializer
from users.permissions import (
    RoleRequiredMixin,
    can_access_tickets,
    can_delete_tickets,
    can_manage_tickets,
    can_update_ticket_status,
    role_required,
)


@role_required(
    can_access_tickets,
    message="You do not have permission to view support tickets.",
)
def ticket_list_view(request):
    tickets = SupportTicket.objects.select_related("restaurant", "order")
    query = request.GET.get("q", "").strip()
    selected_status = request.GET.get("status", "")
    selected_priority = request.GET.get("priority", "")

    if selected_status:
        tickets = tickets.filter(status=selected_status)
    if selected_priority:
        tickets = tickets.filter(priority=selected_priority)
    if query:
        tickets = tickets.filter(
            Q(restaurant__name__icontains=query)
            | Q(issue_type__icontains=query)
            | Q(description__icontains=query)
        )

    context = {
        "tickets": tickets,
        "status_choices": SupportTicket.Status.choices,
        "priority_choices": SupportTicket.Priority.choices,
        "selected_status": selected_status,
        "selected_priority": selected_priority,
        "query": query,
    }
    return render(request, "tickets/ticket_list.html", context)


class SupportTicketCreateView(RoleRequiredMixin, SuccessMessageMixin, CreateView):
    model = SupportTicket
    form_class = SupportTicketForm
    template_name = "form.html"
    success_url = reverse_lazy("ticket-web-list")
    success_message = "Support ticket created successfully."
    allowed_role_checks = (can_manage_tickets,)
    permission_denied_message = "You do not have permission to create support tickets."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Create Support Ticket",
                "page_subtitle": "Log a new operational support issue.",
                "submit_label": "Create Ticket",
                "cancel_url": reverse_lazy("ticket-web-list"),
            }
        )
        return context


class SupportTicketUpdateView(RoleRequiredMixin, SuccessMessageMixin, UpdateView):
    model = SupportTicket
    form_class = SupportTicketForm
    template_name = "form.html"
    success_url = reverse_lazy("ticket-web-list")
    success_message = "Support ticket updated successfully."
    allowed_role_checks = (can_manage_tickets,)
    permission_denied_message = "You do not have permission to edit support tickets."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Edit Support Ticket",
                "page_subtitle": "Update the support ticket details.",
                "submit_label": "Save Changes",
                "cancel_url": reverse_lazy("ticket-web-list"),
            }
        )
        return context


class SupportTicketDeleteView(RoleRequiredMixin, DeleteMessageMixin, DeleteView):
    model = SupportTicket
    template_name = "confirm_delete.html"
    success_url = reverse_lazy("ticket-web-list")
    success_message = "Support ticket deleted successfully."
    allowed_role_checks = (can_delete_tickets,)
    permission_denied_message = "You do not have permission to delete support tickets."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Delete Support Ticket",
                "page_subtitle": "This action will permanently remove the support ticket.",
                "cancel_url": reverse_lazy("ticket-web-list"),
                "delete_label": "Delete Ticket",
                "object_label": f"Ticket #{self.object.pk}",
            }
        )
        return context


class SupportTicketStatusUpdateView(RoleRequiredMixin, SuccessMessageMixin, UpdateView):
    model = SupportTicket
    form_class = SupportTicketStatusForm
    template_name = "form.html"
    success_url = reverse_lazy("ticket-web-list")
    success_message = "Support ticket status updated successfully."
    allowed_role_checks = (can_update_ticket_status,)
    permission_denied_message = "You do not have permission to update ticket status."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "page_title": "Update Ticket Status",
                "page_subtitle": f"Change the status for Ticket #{self.object.pk}.",
                "submit_label": "Update Status",
                "cancel_url": reverse_lazy("ticket-web-list"),
            }
        )
        return context


class SupportTicketListCreateView(generics.ListCreateAPIView):
    queryset = SupportTicket.objects.select_related("restaurant", "order")
    serializer_class = SupportTicketSerializer
    permission_classes = [AllowAny]


class SupportTicketDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SupportTicket.objects.select_related("restaurant", "order")
    serializer_class = SupportTicketSerializer
    permission_classes = [AllowAny]


class SupportTicketStatusApiUpdateView(generics.UpdateAPIView):
    queryset = SupportTicket.objects.all()
    serializer_class = SupportTicketStatusUpdateSerializer
    permission_classes = [AllowAny]
