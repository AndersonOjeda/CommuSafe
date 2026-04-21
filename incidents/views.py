from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class IncidentModuleStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(
            {
                "module": "incidents",
                "status": "ready_for_next_increment",
                "message": "La arquitectura base del modulo de incidentes esta preparada.",
            }
        )
