import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coworking.models import Workspace

# Create sample workspaces
workspaces_data = [
    {
        'name': 'Bureau privé Premium',
        'description': 'Bureau privé avec fenêtre et équipements modernes',
        'workspace_type': 'private_office',
        'capacity': 2,
        'price_per_hour': 50.00,
        'amenities': ['wifi', 'climatisation', 'bureau', 'chaises confortables'],
        'is_active': True
    },
    {
        'name': 'Poste partagé standard',
        'description': 'Poste dans un espace collaboratif',
        'workspace_type': 'shared_desk',
        'capacity': 1,
        'price_per_hour': 15.00,
        'amenities': ['wifi', 'tableau blanc', 'imprimante'],
        'is_active': True
    },
    {
        'name': 'Salle de réunion',
        'description': 'Salle de réunion avec équipement audiovisuel',
        'workspace_type': 'meeting_room',
        'capacity': 8,
        'price_per_hour': 75.00,
        'amenities': ['wifi', 'projecteur', 'table de conférence', 'café'],
        'is_active': True
    }
]

for data in workspaces_data:
    ws, created = Workspace.objects.get_or_create(
        name=data['name'],
        defaults=data
    )
    if created:
        print(f"✓ Créé: {ws.name}")
    else:
        print(f"✓ Existe déjà: {ws.name}")

print(f"\nTotal d'espaces: {Workspace.objects.count()}")
