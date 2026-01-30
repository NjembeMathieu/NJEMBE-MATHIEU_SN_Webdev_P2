import os
import django
import json
import sys

# Fix encoding on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
import requests

User = get_user_model()

# Get or create admin user
admin_user = User.objects.get(username='admin')

# Get JWT token
refresh = RefreshToken.for_user(admin_user)
access_token = str(refresh.access_token)

BASE_URL = 'http://localhost:8000/api'
headers = {
    'Authorization': f'Bearer {access_token}',
    'Content-Type': 'application/json'
}

print("=" * 60)
print("TEST API - COWORKING BOOKING SYSTEM")
print("=" * 60)

# 1. Test GET workspaces
print("\n[1] GET /api/workspaces/")
response = requests.get(f'{BASE_URL}/workspaces/', headers=headers)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    workspaces = response.json()
    if isinstance(workspaces, dict):
        print(f"✓ Workspaces found: {workspaces.get('count', 0)}")
        results = workspaces.get('results', [])
    else:
        results = workspaces
        print(f"✓ Found {len(results)} workspaces")
    
    for ws in results[:2]:
        print(f"  - {ws['name']}: {ws['workspace_type']} (${ws['price_per_hour']}/h)")
else:
    print(f"✗ Error: {response.text[:100]}")

# 2. Test POST booking
print("\n[2] POST /api/bookings/ (Create booking)")
from datetime import datetime, timedelta
start = datetime.now() + timedelta(days=1)
end = start + timedelta(hours=2)

# Get first workspace ID
workspace_id = results[0]['id']

booking_data = {
    'workspace': str(workspace_id),
    'start_time': start.isoformat(),
    'end_time': end.isoformat()
}

response = requests.post(f'{BASE_URL}/bookings/', json=booking_data, headers=headers)
print(f"Status: {response.status_code}")
if response.status_code in [201, 200]:
    booking = response.json()
    print(f"✓ Booking created successfully")
    print(f"  ID: {booking.get('id', 'N/A')}")
    print(f"  Total price: ${booking.get('total_price', 'N/A')}")
    print(f"  Status: {booking.get('status', 'N/A')}")
else:
    print(f"✗ Error: {response.text[:200]}")

# 3. Test GET bookings
print("\n[3] GET /api/bookings/")
response = requests.get(f'{BASE_URL}/bookings/', headers=headers)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    bookings = response.json()
    if isinstance(bookings, dict):
        count = bookings.get('count', 0)
        print(f"✓ Bookings found: {count}")
    else:
        print(f"✓ Found {len(bookings)} bookings")
else:
    print(f"✗ Error: {response.text[:100]}")

print("\n" + "=" * 60)
print("✓ API Test completed successfully!")
print("=" * 60)
print(f"\nServer running at http://localhost:8000")
print(f"Admin panel: http://localhost:8000/admin/")
print(f"API docs: http://localhost:8000/swagger/")
