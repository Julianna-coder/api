from django.urls import path
from .views import ReservationListCreateAPIView

urlpatterns = [
    path("reservations/", ReservationListCreateAPIView.as_view(), name="reservations"),
]
