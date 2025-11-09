#!/usr/bin/env python3
"""
Quick Test Script - Verify WhatsApp API Connection

This script tests your API credentials by sending a hello_world template
to the phone number from your curl command.

Usage: python test_connection.py
"""

import os
import requests
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_api_connection():
    """Test the WhatsApp API connection with hello_world template."""
    
    print("=" * 60)
    print("🧪 WhatsApp API Connection Test")
    print("=" * 60)
    
    # Get credentials from .env
    api_token = os.getenv("WHATSAPP_API_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    
    if not api_token or not phone_number_id:
        print("❌ ERROR: Missing credentials in .env file")
        print("\nPlease ensure .env file exists with:")
        print("  WHATSAPP_API_TOKEN=your_token")
        print("  WHATSAPP_PHONE_NUMBER_ID=your_phone_id")
        return False
    
    print(f"\n✓ API Token: {api_token[:20]}...{api_token[-10:]}")
    print(f"✓ Phone Number ID: {phone_number_id}")
    
    # Test phone number from your curl command
    test_phone = "12027662589"
    
    print(f"\n📱 Test Recipient: {test_phone}")
    print(f"📝 Template: hello_world")
    
    # API endpoint
    url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"
    
    # Headers
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    
    # Payload - same as your curl command
    payload = {
        "messaging_product": "whatsapp",
        "to": test_phone,
        "type": "template",
        "template": {
            "name": "hello_world",
            "language": {
                "code": "en_US"
            }
        }
    }
    
    print("\n" + "=" * 60)
    print("📤 Sending test message...")
    print("=" * 60)
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        print(f"\n📊 Response Status: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ SUCCESS! API connection is working!")
            
            response_data = response.json()
            print(f"\n📨 Response:")
            print(json.dumps(response_data, indent=2))
            
            message_id = response_data.get("messages", [{}])[0].get("id")
            if message_id:
                print(f"\n✨ Message ID: {message_id}")
                print(f"💬 Check WhatsApp on {test_phone} for the message!")
            
            return True
        else:
            print("❌ ERROR: API call failed")
            print(f"\n📨 Response:")
            print(json.dumps(response.json(), indent=2))
            
            # Common error troubleshooting
            error_data = response.json()
            if "error" in error_data:
                error_msg = error_data["error"].get("message", "Unknown error")
                print(f"\n💡 Error Message: {error_msg}")
                
                if "token" in error_msg.lower():
                    print("\n🔧 Fix: Check your API token is valid and not expired")
                elif "phone" in error_msg.lower():
                    print("\n🔧 Fix: Verify phone number format and that it's registered")
                elif "template" in error_msg.lower():
                    print("\n🔧 Fix: Ensure 'hello_world' template exists and is approved")
            
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ EXCEPTION: {str(e)}")
        print("\n🔧 Check your internet connection and try again")
        return False
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {str(e)}")
        return False

def main():
    """Main test function."""
    print("\n🚀 Starting WhatsApp API test...\n")
    
    success = test_api_connection()
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 TEST PASSED - Your API is ready to use!")
        print("=" * 60)
        print("\n✅ Next steps:")
        print("   1. Run: streamlit run app.py")
        print("   2. Click 'Initialize Client' in the sidebar")
        print("   3. Start sending messages!")
    else:
        print("❌ TEST FAILED - Please fix the errors above")
        print("=" * 60)
        print("\n🔍 Troubleshooting:")
        print("   1. Check .env file exists and has correct values")
        print("   2. Verify API token is not expired")
        print("   3. Ensure phone number ID is correct")
        print("   4. Check test phone number is registered")
        print("   5. Verify 'hello_world' template is approved")
    
    print()

if __name__ == "__main__":
    main()
