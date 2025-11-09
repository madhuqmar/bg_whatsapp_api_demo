#!/usr/bin/env python3
"""
Debug the hello_world template issue in the app
"""

import os
from dotenv import load_dotenv
from whatsapp_client import WhatsAppClient

load_dotenv()

api_token = os.getenv("WHATSAPP_API_TOKEN")
phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")

client = WhatsAppClient(api_token, phone_number_id)

print("Testing hello_world with different component scenarios:")
print("=" * 60)

# Test 1: No components (None)
print("\n1️⃣ Test: components=None")
try:
    response = client.send_template_message(
        to="12027662589",
        template_name="hello_world",
        language_code="en_US",
        components=None
    )
    print("✅ SUCCESS with components=None")
    print(f"Message ID: {response['messages'][0]['id']}")
except Exception as e:
    print(f"❌ FAILED: {str(e)}")

# Test 2: Empty list
print("\n2️⃣ Test: components=[]")
try:
    response = client.send_template_message(
        to="12027662589",
        template_name="hello_world",
        language_code="en_US",
        components=[]
    )
    print("✅ SUCCESS with components=[]")
    print(f"Message ID: {response['messages'][0]['id']}")
except Exception as e:
    print(f"❌ FAILED: {str(e)}")

# Test 3: Not passing components parameter at all (default)
print("\n3️⃣ Test: No components parameter (default)")
try:
    response = client.send_template_message(
        to="12027662589",
        template_name="hello_world",
        language_code="en_US"
    )
    print("✅ SUCCESS with default")
    print(f"Message ID: {response['messages'][0]['id']}")
except Exception as e:
    print(f"❌ FAILED: {str(e)}")

print("\n" + "=" * 60)
print("Recommendation: Use components=None or don't pass components")
