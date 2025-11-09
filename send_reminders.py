"""
Automated Appointment Reminder Script for BGorgeous

This script reads booking data and sends appointment reminders
24 hours before the scheduled appointment time.

Usage:
    python send_reminders.py

Prerequisites:
    - .env file with API credentials
    - sample_bookings.csv with appointment data
"""

import os
from datetime import datetime, timedelta
import pandas as pd
from dotenv import load_dotenv
from whatsapp_client import WhatsAppClient

# Load environment variables
load_dotenv()

def parse_appointment_datetime(date_str, time_str):
    """Convert date and time strings to datetime object."""
    try:
        # Assuming format: YYYY-MM-DD and HH:MM
        datetime_str = f"{date_str} {time_str}"
        return datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")
    except Exception as e:
        print(f"Error parsing datetime: {e}")
        return None

def send_appointment_reminders(test_mode=True, hours_before=24):
    """
    Send appointment reminders to customers.
    
    Args:
        test_mode: If True, only print what would be sent (no actual sending)
        hours_before: Send reminder this many hours before appointment
    """
    # Initialize WhatsApp client
    api_token = os.getenv("WHATSAPP_API_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    
    if not api_token or not phone_number_id:
        print("❌ Error: API credentials not found in .env file")
        return
    
    client = WhatsAppClient(api_token, phone_number_id)
    
    # Load bookings data
    try:
        bookings_df = pd.read_csv("sample_bookings.csv")
    except FileNotFoundError:
        print("❌ Error: sample_bookings.csv not found")
        return
    
    print(f"📊 Loaded {len(bookings_df)} bookings")
    print("=" * 60)
    
    # Calculate target time window
    now = datetime.now()
    target_start = now + timedelta(hours=hours_before - 1)
    target_end = now + timedelta(hours=hours_before + 1)
    
    print(f"🕐 Current time: {now.strftime('%Y-%m-%d %H:%M')}")
    print(f"🎯 Sending reminders for appointments between:")
    print(f"   {target_start.strftime('%Y-%m-%d %H:%M')} and")
    print(f"   {target_end.strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)
    
    sent_count = 0
    skipped_count = 0
    error_count = 0
    
    for idx, booking in bookings_df.iterrows():
        customer_name = booking['customer_name']
        phone_number = str(booking['phone_number'])
        salon_name = booking['salon_name']
        appointment_date = booking['appointment_date']
        appointment_time = booking['appointment_time']
        service = booking['service']
        status = booking['status']
        
        # Parse appointment datetime
        appt_datetime = parse_appointment_datetime(appointment_date, appointment_time)
        
        if appt_datetime is None:
            print(f"⚠️  Skipped {customer_name}: Invalid datetime format")
            skipped_count += 1
            continue
        
        # Check if appointment is in target window
        if target_start <= appt_datetime <= target_end and status == 'scheduled':
            print(f"\n📱 Sending reminder to {customer_name}")
            print(f"   Phone: {phone_number}")
            print(f"   Salon: {salon_name}")
            print(f"   Time: {appointment_date} at {appointment_time}")
            print(f"   Service: {service}")
            
            # Format appointment time for message
            formatted_time = appt_datetime.strftime("%I:%M %p, %b %d")
            
            # Build template parameters
            components = [
                {
                    "type": "body",
                    "parameters": [
                        {"type": "text", "text": customer_name},
                        {"type": "text", "text": salon_name},
                        {"type": "text", "text": formatted_time}
                    ]
                }
            ]
            
            if test_mode:
                print("   ✅ TEST MODE: Would send appointment_reminder template")
                print(f"   Parameters: {components}")
                sent_count += 1
            else:
                try:
                    response = client.send_template_message(
                        phone_number,
                        "appointment_reminder",
                        "en_US",
                        components
                    )
                    message_id = response.get("messages", [{}])[0].get("id", "N/A")
                    print(f"   ✅ Sent successfully! Message ID: {message_id}")
                    sent_count += 1
                except Exception as e:
                    print(f"   ❌ Error sending: {str(e)}")
                    error_count += 1
        else:
            # Appointment not in target window
            time_diff = appt_datetime - now
            hours_until = time_diff.total_seconds() / 3600
            print(f"⏭️  Skipped {customer_name}: Appointment in {hours_until:.1f} hours")
            skipped_count += 1
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    print(f"✅ Sent: {sent_count}")
    print(f"⏭️  Skipped: {skipped_count}")
    print(f"❌ Errors: {error_count}")
    print(f"📝 Total: {len(bookings_df)}")
    
    if test_mode:
        print("\n💡 This was a TEST RUN. Set test_mode=False to send actual messages.")

def send_promo_to_segment(segment="all_customers", test_mode=True):
    """
    Send promotional messages to a customer segment.
    
    Args:
        segment: Customer segment to target
        test_mode: If True, only preview (no actual sending)
    """
    # Initialize WhatsApp client
    api_token = os.getenv("WHATSAPP_API_TOKEN")
    phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    
    if not api_token or not phone_number_id:
        print("❌ Error: API credentials not found in .env file")
        return
    
    client = WhatsAppClient(api_token, phone_number_id)
    
    # Load customer data
    try:
        bookings_df = pd.read_csv("sample_bookings.csv")
    except FileNotFoundError:
        print("❌ Error: sample_bookings.csv not found")
        return
    
    print(f"🎯 Sending promo_offer to segment: {segment}")
    print(f"📊 Total customers: {len(bookings_df)}")
    print("=" * 60)
    
    sent_count = 0
    
    for idx, customer in bookings_df.iterrows():
        customer_name = customer['customer_name']
        phone_number = str(customer['phone_number'])
        
        print(f"\n📱 {customer_name} ({phone_number})")
        
        # Build template parameters
        components = [
            {
                "type": "body",
                "parameters": [
                    {"type": "text", "text": customer_name},
                    {"type": "text", "text": "20"}  # Discount percentage
                ]
            }
        ]
        
        if test_mode:
            print("   ✅ TEST MODE: Would send promo_offer template")
            sent_count += 1
        else:
            try:
                response = client.send_template_message(
                    phone_number,
                    "promo_offer",
                    "en_US",
                    components
                )
                message_id = response.get("messages", [{}])[0].get("id", "N/A")
                print(f"   ✅ Sent! Message ID: {message_id}")
                sent_count += 1
            except Exception as e:
                print(f"   ❌ Error: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"📊 Sent {sent_count} promotional messages")
    
    if test_mode:
        print("\n💡 This was a TEST RUN. Set test_mode=False to send actual messages.")

def main():
    """Main function to run reminder script."""
    print("\n" + "=" * 60)
    print("🚀 BGorgeous Automated Reminder System")
    print("=" * 60)
    
    # Menu
    print("\nSelect an option:")
    print("1. Send appointment reminders (24 hours before)")
    print("2. Send promotional offer to all customers")
    print("3. Test mode (preview only)")
    
    try:
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            test = input("Test mode? (y/n): ").strip().lower() == 'y'
            send_appointment_reminders(test_mode=test)
        elif choice == "2":
            test = input("Test mode? (y/n): ").strip().lower() == 'y'
            send_promo_to_segment(test_mode=test)
        elif choice == "3":
            print("\n📋 Running in preview mode...")
            send_appointment_reminders(test_mode=True)
        else:
            print("❌ Invalid choice")
    except KeyboardInterrupt:
        print("\n\n👋 Aborted by user")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
