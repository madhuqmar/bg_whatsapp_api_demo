#!/usr/bin/env python3
"""
Debug script to see exact API error details
"""

import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

api_token = os.getenv("WHATSAPP_API_TOKEN")
phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")

print("=" * 60)
print("Testing different template scenarios")
print("=" * 60)

# Test 1: hello_world (should work)
print("\n1️⃣ Testing: hello_world (no parameters)")
print("-" * 60)

url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"
headers = {
    "Authorization": f"Bearer {api_token}",
    "Content-Type": "application/json"
}

payload1 = {
    "messaging_product": "whatsapp",
    "to": "12027662589",
    "type": "template",
    "template": {
        "name": "hello_world",
        "language": {"code": "en_US"}
    }
}

response1 = requests.post(url, headers=headers, json=payload1)
print(f"Status: {response1.status_code}")
print(f"Response: {json.dumps(response1.json(), indent=2)}")

# Test 2: appointment_reminder with parameters (might fail if not approved)
print("\n\n2️⃣ Testing: appointment_reminder (with parameters)")
print("-" * 60)

payload2 = {
    "messaging_product": "whatsapp",
    "to": "12027662589",
    "type": "template",
    "template": {
        "name": "appointment_reminder",
        "language": {"code": "en_US"},
        "components": [
            {
                "type": "body",
                "parameters": [
                    {"type": "text", "text": "Madhu"},
                    {"type": "text", "text": "Glow Spa"},
                    {"type": "text", "text": "3:00 PM, Nov 9"}
                ]
            }
        ]
    }
}

response2 = requests.post(url, headers=headers, json=payload2)
print(f"Status: {response2.status_code}")
print(f"Response: {json.dumps(response2.json(), indent=2)}")

if response2.status_code != 200:
    print("\n❌ appointment_reminder template not found/approved")
    print("💡 This template needs to be created in Meta Business Manager")

# Test 3: Empty components array (common mistake)
print("\n\n3️⃣ Testing: hello_world with empty components array")
print("-" * 60)

payload3 = {
    "messaging_product": "whatsapp",
    "to": "12027662589",
    "type": "template",
    "template": {
        "name": "hello_world",
        "language": {"code": "en_US"},
        "components": []  # This might cause issues
    }
}

response3 = requests.post(url, headers=headers, json=payload3)
print(f"Status: {response3.status_code}")
print(f"Response: {json.dumps(response3.json(), indent=2)}")

print("\n" + "=" * 60)
print("Summary:")
print("=" * 60)
print("✅ hello_world works (it's pre-approved)")
print("❌ Other templates need to be created in Meta Business Manager")
print("\nTo use BGorgeous templates:")
print("1. Go to business.facebook.com")
print("2. Navigate to WhatsApp Manager → Message Templates")
print("3. Create templates: appointment_reminder, welcome_user, etc.")
print("4. Wait for approval (15 min - 48 hours)")
