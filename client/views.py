from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.permissions import IsClient

class ClientDashboard(APIView):
    permission_classes = [IsClient]

    def get(self, request):
        return Response({"message": "Welcome Client", "user": request.user.username})