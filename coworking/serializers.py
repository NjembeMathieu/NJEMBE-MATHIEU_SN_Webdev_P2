from rest_framework import serializers
from .models import Workspace, Booking, User, Payment
from decimal import Decimal


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role')


class WorkspaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workspace
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    workspace_name = serializers.CharField(source='workspace.name', read_only=True)
    price_per_hour = serializers.DecimalField(source='workspace.price_per_hour', read_only=True, max_digits=10, decimal_places=2)

    class Meta:
        model = Booking
        fields = ('id', 'user', 'workspace', 'workspace_name', 'price_per_hour', 'start_time', 'end_time', 
                  'status', 'total_price', 'notes', 'created_at', 'updated_at')
        read_only_fields = ('total_price', 'status', 'created_at', 'updated_at', 'user')

    def validate(self, data):
        """Je vérifie que les horaires de réservation sont valides"""
        start_time = data.get('start_time')
        end_time = data.get('end_time')

        if end_time <= start_time:
            raise serializers.ValidationError("End time must be after start time.")

        from datetime import timedelta
        duration = (end_time - start_time).total_seconds() / 3600
        if duration < 0.5:
            raise serializers.ValidationError("Minimum booking duration is 30 minutes.")
        if duration > 8:
            raise serializers.ValidationError("Maximum booking duration is 8 hours.")

        return data


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'
