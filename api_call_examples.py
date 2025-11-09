"""
Direct API Call Example for BGorgeous WhatsApp Integration

This script demonstrates the exact API call format for sending
appointment reminders using the WhatsApp Business API.

Based on the example provided in the requirements.
"""

import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_appointment_reminder_example():
    """
    Example: Send appointment reminder using direct API call.
    
    This demonstrates the exact format shown in the BGorgeous requirements.
    """
    
    # Get credentials from environment
    access_token = os.getenv("WHATSAPP_API_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    
    # Customer phone number (without + prefix, check your API docs for format)
    customer_phone = "1234567890"  # Replace with actual customer number
    
    # API endpoint
    url = f"https://graph.facebook.com/v20.0/{phone_number_id}/messages"
    
    # Headers
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    # Payload - Appointment Reminder Template
    payload = {
        "messaging_product": "whatsapp",
        "to": customer_phone,
        "type": "template",
        "template": {
            "name": "appointment_reminder",
            "language": {"code": "en_US"},
            "components": [
                {
                    "type": "body",
                    "parameters": [
                        {"type": "text", "text": "Madhu"},           # Customer name
                        {"type": "text", "text": "Glow Spa"},        # Salon name
                        {"type": "text", "text": "3:00 PM, Nov 9"}   # Appointment time
                    ]
                }
            ]
        }
    }
    
    print("=" * 60)
    print("📤 SENDING APPOINTMENT REMINDER")
    print("=" * 60)
    print(f"URL: {url}")
    print(f"\nPayload:")
    print(json.dumps(payload, indent=2))
    print("=" * 60)
    
    try:
        # Make the API request
        response = requests.post(url, headers=headers, json=payload)
        
        # Check response
        if response.status_code == 200:
            print("✅ SUCCESS!")
            print(f"\nResponse:")
            print(json.dumps(response.json(), indent=2))
            
            message_id = response.json().get("messages", [{}])[0].get("id")
            print(f"\n📨 Message ID: {message_id}")
        else:
            print(f"❌ ERROR: {response.status_code}")
            print(f"\nResponse:")
            print(json.dumps(response.json(), indent=2))
    
    except Exception as e:
        print(f"❌ Exception occurred: {str(e)}")

def send_welcome_message_example():
    """Example: Send welcome message to new customer."""
    
    access_token = os.getenv("WHATSAPP_API_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    customer_phone = "1234567890"
    
    url = f"https://graph.facebook.com/v20.0/{phone_number_id}/messages"
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "messaging_product": "whatsapp",
        "to": customer_phone,
        "type": "template",
        "template": {
            "name": "welcome_user",
            "language": {"code": "en_US"},
            "components": [
                {
                    "type": "body",
                    "parameters": [
                        {"type": "text", "text": "Madhu"}  # Customer name
                    ]
                }
            ]
        }
    }
    
    print("=" * 60)
    print("📤 SENDING WELCOME MESSAGE")
    print("=" * 60)
    print(json.dumps(payload, indent=2))
    print("=" * 60)
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        print(f"Status: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def send_promo_offer_example():
    """Example: Send promotional offer."""
    
    access_token = os.getenv("WHATSAPP_API_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    customer_phone = "1234567890"
    
    url = f"https://graph.facebook.com/v20.0/{phone_number_id}/messages"
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "messaging_product": "whatsapp",
        "to": customer_phone,
        "type": "template",
        "template": {
            "name": "promo_offer",
            "language": {"code": "en_US"},
            "components": [
                {
                    "type": "body",
                    "parameters": [
                        {"type": "text", "text": "Madhu"},  # Customer name
                        {"type": "text", "text": "20"}      # Discount percentage
                    ]
                }
            ]
        }
    }
    
    print("=" * 60)
    print("📤 SENDING PROMOTIONAL OFFER")
    print("=" * 60)
    print(json.dumps(payload, indent=2))
    print("=" * 60)
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        print(f"Status: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def send_review_request_example():
    """Example: Send review request after appointment."""
    
    access_token = os.getenv("WHATSAPP_API_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    customer_phone = "1234567890"
    
    url = f"https://graph.facebook.com/v20.0/{phone_number_id}/messages"
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "messaging_product": "whatsapp",
        "to": customer_phone,
        "type": "template",
        "template": {
            "name": "review_request",
            "language": {"code": "en_US"},
            "components": [
                {
                    "type": "body",
                    "parameters": [
                        {"type": "text", "text": "Madhu"},      # Customer name
                        {"type": "text", "text": "Glow Spa"}   # Salon name
                    ]
                }
            ]
        }
    }
    
    print("=" * 60)
    print("📤 SENDING REVIEW REQUEST")
    print("=" * 60)
    print(json.dumps(payload, indent=2))
    print("=" * 60)
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        print(f"Status: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def main():
    """Main menu for testing different message types."""
    
    print("\n" + "=" * 60)
    print("🚀 BGorgeous WhatsApp API - Direct Call Examples")
    print("=" * 60)
    print("\nThese examples show the exact API format for each template.")
    print("\nSelect a template to test:")
    print("1. Appointment Reminder (24h before)")
    print("2. Welcome Message (new user signup)")
    print("3. Promotional Offer (marketing)")
    print("4. Review Request (post-appointment)")
    print("5. Show all payload examples (no sending)")
    
    try:
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == "1":
            send_appointment_reminder_example()
        elif choice == "2":
            send_welcome_message_example()
        elif choice == "3":
            send_promo_offer_example()
        elif choice == "4":
            send_review_request_example()
        elif choice == "5":
            print("\n📋 Showing all payload formats...\n")
            # Just show the payloads without sending
            print("1. APPOINTMENT REMINDER:")
            print(json.dumps({
                "messaging_product": "whatsapp",
                "to": "<PHONE>",
                "type": "template",
                "template": {
                    "name": "appointment_reminder",
                    "language": {"code": "en_US"},
                    "components": [{
                        "type": "body",
                        "parameters": [
                            {"type": "text", "text": "{{customer_name}}"},
                            {"type": "text", "text": "{{salon_name}}"},
                            {"type": "text", "text": "{{appointment_time}}"}
                        ]
                    }]
                }
            }, indent=2))
            
            print("\n2. WELCOME MESSAGE:")
            print(json.dumps({
                "messaging_product": "whatsapp",
                "to": "<PHONE>",
                "type": "template",
                "template": {
                    "name": "welcome_user",
                    "language": {"code": "en_US"},
                    "components": [{
                        "type": "body",
                        "parameters": [
                            {"type": "text", "text": "{{customer_name}}"}
                        ]
                    }]
                }
            }, indent=2))
            
            print("\n3. PROMO OFFER:")
            print(json.dumps({
                "messaging_product": "whatsapp",
                "to": "<PHONE>",
                "type": "template",
                "template": {
                    "name": "promo_offer",
                    "language": {"code": "en_US"},
                    "components": [{
                        "type": "body",
                        "parameters": [
                            {"type": "text", "text": "{{customer_name}}"},
                            {"type": "text", "text": "{{discount_percent}}"}
                        ]
                    }]
                }
            }, indent=2))
        else:
            print("❌ Invalid choice")
    
    except KeyboardInterrupt:
        print("\n\n👋 Aborted by user")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
