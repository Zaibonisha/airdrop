import os
import sys
import django
import random
from datetime import datetime
import time

# ----------------------------
# Adjust Python path dynamically
# ----------------------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

# ----------------------------
# Django setup
# ----------------------------
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")
django.setup()

# ----------------------------
# Import Django models & integrations
# ----------------------------
from api.models import DemoEvent  # <-- updated path
from integrations import triggerAllAutomations

# ----------------------------
# Function to simulate demo events
# ----------------------------
def simulate_event():
    event_data = {
        "event_name": "DemoEvent",
        "wallet": f"0xABC{random.randint(1000,9999)}",
        "amount": round(random.random() * 10, 2),
        "timestamp": datetime.now()
    }

    # Save to Django DB
    DemoEvent.objects.create(**event_data)

    # Trigger demo automations
    triggerAllAutomations(event_data)

    print("🚀 Demo event triggered", event_data)

# ----------------------------
# Main loop
# ----------------------------
if __name__ == "__main__":
    while True:
        simulate_event()
        time.sleep(5)
