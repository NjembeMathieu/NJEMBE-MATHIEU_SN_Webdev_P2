from rest_framework import routers
from django.urls import path, include
from .views import WorkspaceViewSet, BookingViewSet

router = routers.DefaultRouter()
router.register(r'workspaces', WorkspaceViewSet, basename='workspace')
router.register(r'bookings', BookingViewSet, basename='booking')

urlpatterns = [
    path('', include(router.urls)),
]
