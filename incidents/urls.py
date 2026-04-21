from django.urls import path

from incidents.views import IncidentModuleStatusView

urlpatterns = [
    path("status/", IncidentModuleStatusView.as_view(), name="incidents-status"),
]
