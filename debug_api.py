import os
import django
import sys

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
import requests
import json

User = get_user_model()

# Get admin user
admin_user = User.objects.get(username='admin')

# Get JWT token
refresh = RefreshToken.for_user(admin_user)
access_token = str(refresh.access_token)

BASE_URL = 'http://localhost:8000/api'
headers = {
    'Authorization': f'Bearer {access_token}',
    'Content-Type': 'application/json'
}

# Get workspaces
response = requests.get(f'{BASE_URL}/workspaces/', headers=headers)
workspaces = response.json()
results = workspaces.get('results', workspaces if isinstance(workspaces, list) else [])

# Debug: print workspace data
print("Workspace data:")
print(json.dumps(results[0], indent=2))

from datetime import datetime, timedelta
start = datetime.now() + timedelta(days=1)
end = start + timedelta(hours=2)

workspace_id = results[0]['id']

booking_data = {
    'workspace': str(workspace_id),
    'start_time': start.isoformat(),
    'end_time': end.isoformat()
}

print("\nBooking data to send:")
print(json.dumps(booking_data, indent=2))

# Try to create booking
response = requests.post(f'{BASE_URL}/bookings/', json=booking_data, headers=headers)
print(f"\nStatus: {response.status_code}")
print("Response:")
print(response.text[:500])
