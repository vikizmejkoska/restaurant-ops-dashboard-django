from django.urls import path

from .views import OrderDetailView, OrderListCreateView, OrderStatusApiUpdateView

urlpatterns = [
    path("", OrderListCreateView.as_view(), name="order-list-create"),
    path("<int:pk>/", OrderDetailView.as_view(), name="order-detail"),
    path("<int:pk>/status/", OrderStatusApiUpdateView.as_view(), name="order-status-update"),
]
