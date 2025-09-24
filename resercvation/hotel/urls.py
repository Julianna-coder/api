from django.urls import path
from .views import HotelListCreateAPIView, HotelDetailAPIView

urlpatterns = [
    path("hotels/", HotelListCreateAPIView.as_view(), name="hotel-list"),
    path("hotels/<int:pk>/", HotelDetailAPIView.as_view(), name="hotel-detail"),
]
