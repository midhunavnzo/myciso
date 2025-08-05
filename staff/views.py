from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.permissions import IsAdmin, IsStaff

class AdminDashboard(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        return Response({"message": "Welcome Admin", "user": request.user.username})


class StaffDashboard(APIView):
    permission_classes = [IsStaff]

    def get(self, request):
        return Response({"message": "Welcome Staff", "user": request.user.username})