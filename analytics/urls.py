from django.urls import path
from django.views.generic.base import RedirectView

from .views import DashboardAnalyticsView

urlpatterns = [
    path("", RedirectView.as_view(url="dashboard/", permanent=False), name="analytics-root"),
    path("dashboard/", DashboardAnalyticsView.as_view(), name="analytics-dashboard"),
]
