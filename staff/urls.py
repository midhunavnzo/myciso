from django.urls import path
from .views import AdminDashboard, StaffDashboard

urlpatterns = [
    path('admin/', AdminDashboard.as_view()),
    path('staff/', StaffDashboard.as_view()),
]