from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.utils import timezone
import uuid


class User(AbstractUser):
    ROLE_CHOICES = (
        ('member', 'Membre'),
        ('admin', 'Administrateur'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    phone = models.CharField(max_length=20, blank=True, null=True)
    company = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class Workspace(models.Model):
    TYPE_CHOICES = (
        ('private_office', 'Bureau privé'),
        ('shared_desk', 'Poste partagé'),
        ('meeting_room', 'Salle de réunion'),
        ('event_space', 'Espace événementiel'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    description = models.TextField()
    workspace_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    capacity = models.IntegerField()
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=2)
    amenities = models.JSONField(default=list)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Espace de travail"
        verbose_name_plural = "Espaces de travail"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.get_workspace_type_display()})"


class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('cancelled', 'Annulée'),
        ('completed', 'Terminée'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name='bookings')
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name='bookings')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Réservation"
        verbose_name_plural = "Réservations"
        ordering = ['-start_time']
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['workspace', 'start_time', 'end_time']),
        ]

    def __str__(self):
        return f"Réservation #{self.id} - {self.user.username}"

    def clean(self):
        # Je vérifie que la fin c'est bien après le début (sinon c'est pas bon)
        if self.end_time <= self.start_time:
            raise ValidationError("L'heure de fin doit être après l'heure de début.")

        # Je fais en sorte que personne puisse booker moins de 30 minutes
        duration = self.end_time - self.start_time
        if duration.total_seconds() < 1800:
            raise ValidationError("La durée minimale de réservation est de 30 minutes.")

        # Je limite à 8 heures max pour pas monopoliser les espaces
        if duration.total_seconds() > 28800:
            raise ValidationError("La durée maximale de réservation est de 8 heures.")

        # Je check qu'il y a pas déjà quelqu'un qui a booké cet espace au même moment
        if self.status in ['pending', 'confirmed']:
            overlapping = Booking.objects.filter(
                workspace=self.workspace,
                status__in=['pending', 'confirmed'],
                start_time__lt=self.end_time,
                end_time__gt=self.start_time
            ).exclude(id=self.id)

            if overlapping.exists():
                raise ValidationError("Cet espace est déjà réservé pour cette plage horaire.")

    def save(self, *args, **kwargs):
        self.full_clean()
        if not self.total_price:
            from decimal import Decimal
            duration_hours = Decimal((self.end_time - self.start_time).total_seconds() / 3600)
            self.total_price = duration_hours * self.workspace.price_per_hour
        super().save(*args, **kwargs)


class Payment(models.Model):
    STATUS_CHOICES = (
        ('pending', 'En attente'),
        ('completed', 'Terminée'),
        ('failed', 'Échouée'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    provider = models.CharField(max_length=100, blank=True, null=True)
    transaction_id = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Paiement"
        verbose_name_plural = "Paiements"

    def __str__(self):
        return f"Paiement #{self.id} - {self.status}"
