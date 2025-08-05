from django.urls import path
from .views import ClientDashboard

urlpatterns = [
    path('dashboard/', ClientDashboard.as_view()),
]