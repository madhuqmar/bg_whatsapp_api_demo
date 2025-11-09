#!/usr/bin/env python3
"""
Quick Demo - Send hello_world template through the app
This works immediately without creating templates in Meta
"""

import os
from dotenv import load_dotenv
from whatsapp_client import WhatsAppClient

load_dotenv()

api_token = os.getenv("WHATSAPP_API_TOKEN")
phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")

client = WhatsAppClient(api_token, phone_number_id)

print("=" * 60)
print("🎯 Quick Demo - Sending hello_world template")
print("=" * 60)
print("\nThis template is pre-approved and works immediately!")
print(f"Sending to: 12027662589")
print()

try:
    response = client.send_template_message(
        to="12027662589",
        template_name="hello_world",
        language_code="en_US"
    )
    
    print("✅ SUCCESS!")
    print(f"\nMessage ID: {response['messages'][0]['id']}")
    print(f"Status: {response['messages'][0]['message_status']}")
    print("\n💬 Check your WhatsApp!")
    
except Exception as e:
    print(f"❌ Error: {str(e)}")

print("\n" + "=" * 60)
print("📋 Next Steps:")
print("=" * 60)
print("1. ✅ hello_world works - you can demo this immediately!")
print("2. ⏳ Create BGorgeous templates in Meta Business Manager")
print("3. 📖 See QUICKSTART.md for template creation guide")
print("\nYour Streamlit app is ready at: http://localhost:8501")
print("Use 'hello_world' template in the BGorgeous Templates tab!")
