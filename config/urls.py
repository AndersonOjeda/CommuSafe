from django.contrib import admin
from django.urls import include, path

from core.views import AdminOnlyTestView, FrontendDemoView, RootStatusView

urlpatterns = [
    path("", FrontendDemoView.as_view(), name="frontend-home"),
    path("frontend/", FrontendDemoView.as_view(), name="frontend-demo"),
    path("api/status/", RootStatusView.as_view(), name="root-status"),
    path("admin/", admin.site.urls),
    path("api/", include("users.urls")),
    path("api/admin-only-test/", AdminOnlyTestView.as_view(), name="admin-only-test"),
    path("api/incidents/", include("incidents.urls")),
]
