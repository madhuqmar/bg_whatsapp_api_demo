#!/usr/bin/env python3
"""
Quick test to verify the template message fix
"""

import os
from dotenv import load_dotenv
from whatsapp_client import WhatsAppClient

load_dotenv()

# Initialize client
api_token = os.getenv("WHATSAPP_API_TOKEN")
phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")

client = WhatsAppClient(api_token, phone_number_id)

print("Testing template message with hello_world...")
print("=" * 60)

try:
    # Test with hello_world template (no parameters)
    response = client.send_template_message(
        to="12027662589",
        template_name="hello_world",
        language_code="en_US"
    )
    
    print("✅ SUCCESS!")
    print(f"Response: {response}")
    print(f"\nMessage ID: {response.get('messages', [{}])[0].get('id')}")
    
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    print("\nThis error message should now be more detailed.")
