from django.urls import path

from .views import (
    SupportTicketDetailView,
    SupportTicketListCreateView,
    SupportTicketStatusApiUpdateView,
)

urlpatterns = [
    path("", SupportTicketListCreateView.as_view(), name="ticket-list-create"),
    path("<int:pk>/", SupportTicketDetailView.as_view(), name="ticket-detail"),
    path("<int:pk>/status/", SupportTicketStatusApiUpdateView.as_view(), name="ticket-status-update"),
]
