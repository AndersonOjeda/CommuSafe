from django.views.generic import TemplateView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from core.permissions import IsAdminRole


class FrontendDemoView(TemplateView):
    template_name = "core/frontend_demo.html"


class RootStatusView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        return Response(
            {
                "project": "CommuSafe",
                "status": "running",
                "message": "Backend operativo del primer avance funcional.",
                "endpoints": {
                    "status": "/api/status/",
                    "frontend_home": "/",
                    "frontend_demo": "/frontend/",
                    "auth_register": "/api/register/",
                    "auth_login": "/api/login/",
                    "auth_refresh": "/api/token/refresh/",
                    "auth_profile": "/api/profile/",
                    "admin_only_test": "/api/admin-only-test/",
                    "incidents_status": "/api/incidents/status/",
                },
            }
        )


class AdminOnlyTestView(APIView):
    permission_classes = [IsAuthenticated, IsAdminRole]

    def get(self, request, *args, **kwargs):
        return Response(
            {
                "message": "Acceso permitido para administradores.",
                "user": request.user.email,
                "rol": request.user.rol,
            }
        )
