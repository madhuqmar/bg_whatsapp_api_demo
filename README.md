# 💬 WhatsApp API Demo - BGorgeous Beauty Booking Platform

A comprehensive Streamlit application demonstrating WhatsApp Business API integration for BGorgeous - a beauty services booking platform. Send automated appointment reminders, welcome messages, promotional offers, and customer engagement messages.

## 🌟 Features

### BGorgeous-Specific Templates
- **Welcome Message**: Sent when new customers register
- **Appointment Reminder**: 24-hour advance notice for bookings
- **Review Request**: Post-appointment feedback collection
- **Promotional Offer**: Marketing campaigns for returning customers
- **Referral Invitation**: Customer referral program messages

### Demo Workflow
- **Customer Journey Simulation**: Complete 4-step workflow from signup to promotion
- **Automated Reminders**: Time-based trigger simulation
- **Customer Segmentation**: Target specific customer groups
- **Bulk Messaging**: Send to multiple customers at once

### Standard Features
- **Text Messages**: Send simple text messages with URL preview options
- **Media Messages**: Share images, videos, audio files, and documents
- **Location Sharing**: Send geographic locations with names and addresses
- **Message History**: Track all sent messages with timestamps
- **Real-time Statistics**: Monitor messages sent during your session

## 📋 Prerequisites

Before running this application, you need:

1. **WhatsApp Business Account**: Sign up at [Facebook Business](https://business.facebook.com/)
2. **WhatsApp Business API Access**: Set up through [Meta for Developers](https://developers.facebook.com/)
3. **API Credentials**:
   - API Token (Access Token)
   - Phone Number ID (Your WhatsApp Business Phone Number ID)

## 🚀 Installation

### 1. Clone or Download the Project

```bash
cd whatsapp_api_demo
```

### 2. Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```env
WHATSAPP_API_TOKEN=your_api_token_here
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id_here
```

## 🎯 Quick Start

### Option 1: Streamlit Web App (Recommended for Demo)

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Option 2: Python Scripts (For Automation)

**Send automated reminders:**
```bash
python send_reminders.py
```

**Test API calls directly:**
```bash
python api_call_examples.py
```

See [QUICKSTART.md](QUICKSTART.md) for detailed 5-minute setup guide.

## 🎯 Usage

### Streamlit App Interface

1. **Initialize the Client**
   - Open sidebar
   - Enter API Token and Phone Number ID
   - Click "Initialize Client"

2. **BGorgeous Templates Tab**
   - Select from pre-configured templates:
     - Appointment Reminder
     - Welcome Message
     - Review Request
     - Promotional Offer
     - Referral Invitation
   - Fill in template parameters
   - Preview or send messages

3. **Demo Workflow Tab**
   - Simulate complete customer journey
   - Select workflow steps (1-4)
   - Preview or execute workflow
   - See real-time message sending

4. **Customer Segments Tab**
   - Choose customer segment:
     - New Users (registered in last 7 days)
     - Active Bookers (bookings in last 30 days)
     - Lapsed Customers (no booking in 90+ days)
     - VIP Customers (10+ completed bookings)
   - Select template to send
   - Test single or send bulk messages

### Using Python Scripts

**Automated Appointment Reminders:**
```bash
python send_reminders.py
```
Features:
- Reads from `sample_bookings.csv`
- Sends reminders 24 hours before appointments
- Test mode for previewing before sending

**Direct API Examples:**
```bash
python api_call_examples.py
```
Shows exact API payload format for each template.

### Message Types Supported

#### 📝 Text Messages (Standard Tab)
- Enter recipient phone number
- Type your message
- Optionally enable URL preview
- Click "Send Text Message"

#### 🖼️ Media Messages
- Select media type (image, video, audio, document)
- Provide media URL
- Add optional caption
- Click "Send Media Message"

**Supported Formats:**
- Images: JPG, PNG
- Videos: MP4, 3GP
- Audio: MP3, OGG
- Documents: PDF, DOC, DOCX

#### 📍 Location
- Enter latitude and longitude
- Add location name and address
- Click "Send Location"

#### 📋 Template Messages
- Enter template name (must be pre-approved)
- Specify language code (e.g., en_US, es_MX)
- Add parameters in JSON format
- Click "Send Template Message"

**Example Template Parameters:**
```json
[
  {
    "type": "text",
    "text": "John"
  }
]
```

### View Message History

Click on the **Message History** tab to see all sent messages with:
- Message type and recipient
- Status and Message ID
- Timestamp and content

## 📁 Project Structure

```
whatsapp_api_demo/
├── app.py                      # Main Streamlit application
├── whatsapp_client.py          # WhatsApp API client class
├── bgorgeous_templates.py      # BGorgeous template configurations
├── send_reminders.py           # Automated reminder script
├── api_call_examples.py        # Direct API call examples
├── sample_bookings.csv         # Sample customer booking data
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
└── QUICKSTART.md              # 5-minute setup guide
```

## 💼 BGorgeous Use Cases

### 1. New Customer Welcome (Immediate)
**Trigger:** User completes registration  
**Template:** `welcome_user`  
**Message:** "Welcome to BGorgeous, {{name}}! 💇✨"

### 2. Appointment Reminder (24h before)
**Trigger:** 24 hours before scheduled appointment  
**Template:** `appointment_reminder`  
**Message:** "💇 Reminder: Hi {{name}}, your appointment at {{salon}} is at {{time}}."

### 3. Review Request (2h after appointment)
**Trigger:** 2 hours post-appointment  
**Template:** `review_request`  
**Message:** "Hi {{name}}! 🌟 How was your visit to {{salon}}? Share your feedback!"

### 4. Promotional Offer (1 week later)
**Trigger:** 7 days after last visit  
**Template:** `promo_offer`  
**Message:** "✨ Special offer for {{name}}! Enjoy {{discount}}% off your next booking!"

### 5. Referral Program (Ongoing)
**Trigger:** High satisfaction customers  
**Template:** `referral_invite`  
**Message:** "Hey {{name}}! Invite friends & earn {{reward}} when they book!"

## 🔧 Configuration Options

### Phone Number Format

Phone numbers should be entered without the `+` symbol or country code prefix in some configurations. For example:
- ✅ `1234567890`
- ❌ `+1234567890`

Refer to your WhatsApp Business API documentation for the exact format required.

### API Version

This application uses WhatsApp Business API v18.0. To change the version, modify the `base_url` in `whatsapp_client.py`:

```python
self.base_url = f"https://graph.facebook.com/v18.0/{phone_number_id}/messages"
```

## 🐛 Troubleshooting

### Common Issues

1. **"Client not initialized" error**
   - Make sure you've entered both API Token and Phone Number ID
   - Click the "Initialize Client" button

2. **"Authentication failed" error**
   - Verify your API token is correct and not expired
   - Check that your token has the required permissions

3. **"Invalid phone number" error**
   - Ensure phone number format matches API requirements
   - Check that the number is registered with WhatsApp

4. **Template message fails**
   - Verify the template name is correct
   - Ensure the template is approved in your WhatsApp Business account
   - Check that parameter count matches template requirements

## 📚 API Documentation

For more details on the WhatsApp Business API:
- [Official Documentation](https://developers.facebook.com/docs/whatsapp)
- [API Reference](https://developers.facebook.com/docs/whatsapp/cloud-api/reference)
- [Message Templates](https://developers.facebook.com/docs/whatsapp/message-templates)

## 🔒 Security Notes

- **Never commit your `.env` file** to version control
- Keep your API token secure and rotate it regularly
- Use environment variables for sensitive data
- Implement rate limiting for production use
- Monitor API usage to avoid unexpected charges

## 📝 License

This project is provided as-is for demonstration purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 💡 Tips

- Test with your own phone number first
- Keep messages concise and relevant
- Follow WhatsApp's Business Policy
- Monitor your API usage and costs
- Use templates for automated notifications

## 🆘 Support

For issues with:
- **This application**: Check the troubleshooting section above
- **WhatsApp API**: Contact Meta Support or check their documentation
- **Streamlit**: Visit [Streamlit Documentation](https://docs.streamlit.io/)

---

Built with ❤️ using Streamlit and WhatsApp Business API
