from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from .models import Workspace, Booking
from .serializers import WorkspaceSerializer, BookingSerializer


class WorkspaceViewSet(viewsets.ModelViewSet):
    queryset = Workspace.objects.filter(is_active=True)
    serializer_class = WorkspaceSerializer
    permission_classes = [permissions.IsAuthenticated]


class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.all()

    def create(self, request, *args, **kwargs):
        """Je crée une nouvelle réservation pour l'utilisateur"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        try:
            # Je dois associer la réservation à l'utilisateur qui la fait
            booking = Booking.objects.create(
                user=request.user,
                workspace=serializer.validated_data['workspace'],
                start_time=serializer.validated_data['start_time'],
                end_time=serializer.validated_data['end_time'],
                notes=serializer.validated_data.get('notes', '')
            )
            return Response(self.get_serializer(booking).data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['GET'])
    def my_bookings(self, request):
        bookings = self.get_queryset().filter(user=request.user)
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)
