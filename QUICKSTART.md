# 🚀 Quick Start Guide - BGorgeous WhatsApp API Demo

## 📋 Prerequisites Checklist

Before you begin, make sure you have:

- [ ] Python 3.8+ installed
- [ ] WhatsApp Business Account created
- [ ] Meta Developer Account with API access
- [ ] API Token (Access Token)
- [ ] Phone Number ID

## ⚡ 5-Minute Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Credentials

```bash
cp .env.example .env
```

Edit `.env` file:
```env
WHATSAPP_API_TOKEN=your_actual_token_here
WHATSAPP_PHONE_NUMBER_ID=your_phone_id_here
```

### 3. Run the App

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 🎯 Demo Scenarios

### Scenario 1: Quick Template Test (2 minutes)

1. **Initialize Client**: Enter credentials in sidebar → Click "Initialize Client"
2. **Go to "BGorgeous Templates" tab**
3. **Select "Appointment Reminder"**
4. **Fill in**:
   - Customer Name: Madhu
   - Salon Name: Glow Spa  
   - Appointment Time: 3:00 PM, Nov 9
   - Phone Number: Your test number
5. **Check "Test Mode"** for preview
6. **Click "Send Template Message"**

### Scenario 2: Customer Journey Simulation (5 minutes)

1. **Go to "Demo Workflow" tab**
2. **Fill in customer details**:
   - Name: Madhu Kumar
   - Phone: Your test number
   - Salon: Glow Spa
   - Time: 3:00 PM, Nov 9
3. **Select Steps**: Choose steps 1 & 2
4. **Mode**: Select "Preview Only" first
5. **Click "Run Simulation"**
6. Review the workflow, then switch to "Send Messages"

### Scenario 3: Bulk Messaging Demo (3 minutes)

1. **Go to "Customer Segments" tab**
2. **Select Segment**: Active Bookers
3. **Choose Template**: Promo Offer
4. **View sample customers** from CSV
5. **Send Mode**: Try "Test (Single)" first
6. **For bulk**: Switch to "Bulk (All)" and run

## 🎨 BGorgeous Use Cases

### Template Examples

#### 1. **Welcome Message** (When user signs up)
```
Welcome to BGorgeous, {{customer_name}}! 💇✨ 
We're excited to help you discover amazing beauty services. 
Book your first appointment today!
```

#### 2. **Appointment Reminder** (24 hours before)
```
💇 Reminder: Hi {{customer_name}}, your appointment at 
{{salon_name}} is scheduled for {{appointment_time}}. 
See you soon!
```

#### 3. **Review Request** (After appointment)
```
Hi {{customer_name}}! 🌟 We hope you enjoyed your visit to 
{{salon_name}}. Please share your feedback to help us improve!
```

#### 4. **Promotional Offer** (1 week later)
```
✨ Special offer for {{customer_name}}! Enjoy {{discount}}% 
off your next BGorgeous booking this weekend! 💆‍♀️
```

## 📊 How to Create Templates in Meta

### Step-by-Step:

1. **Visit Meta Business Manager**
   - Go to [business.facebook.com](https://business.facebook.com)
   - Navigate to WhatsApp Manager

2. **Create Template**
   - Click "Message Templates" → "Create Template"
   - Choose category: **Utility** (for reminders) or **Marketing** (for promos)

3. **Template Configuration**
   - **Name**: `appointment_reminder` (no spaces, lowercase)
   - **Language**: English (US)
   - **Category**: Utility
   
4. **Message Body** (use `{{1}}`, `{{2}}` for variables):
   ```
   💇 Reminder: Hi {{1}}, your appointment at {{2}} is 
   scheduled for {{3}}. See you soon!
   ```

5. **Add Parameters**:
   - Variable 1: Customer Name (e.g., "Madhu")
   - Variable 2: Salon Name (e.g., "Glow Spa")
   - Variable 3: Appointment Time (e.g., "3:00 PM, Nov 9")

6. **Submit & Wait**
   - Submit for review
   - Test accounts: ~15 minutes approval
   - Production: 24-48 hours

7. **Use in App**
   - Once approved, use exact template name in the app
   - Match parameter count and order

## 🔧 Testing Tips

### Use Test Phone Numbers

For testing, use these formats:
- ✅ `1234567890` (without + or country code in some configs)
- ❌ `+1234567890` (check your API docs)

### Start with Test Mode

1. Always enable **"Test Mode (Preview Only)"** first
2. Review the JSON payload
3. Then switch to actual sending

### Monitor API Responses

- Check message IDs in responses
- Save IDs for tracking delivery status
- Monitor your Meta dashboard for usage

## 📱 Sample Bookings Data

The app includes `sample_bookings.csv` with 10 test customers:

| Customer | Phone | Salon | Date | Service |
|----------|-------|-------|------|---------|
| Madhu Kumar | 1234567890 | Glow Spa | Nov 9 | Haircut |
| Priya Sharma | 2345678901 | Radiance | Nov 9 | Facial |
| ... | ... | ... | ... | ... |

## 🐛 Troubleshooting

### Error: "Client not initialized"
**Solution**: Enter API token and phone ID in sidebar, click "Initialize Client"

### Error: "Template not found"
**Solution**: 
1. Verify template name exactly matches what's in Meta
2. Ensure template is approved (check status in Meta Business Manager)
3. Case-sensitive: use `appointment_reminder` not `Appointment_Reminder`

### Error: "Invalid phone number"
**Solution**: 
1. Remove `+` and country code prefixes
2. Check format in your API documentation
3. Try with your own verified WhatsApp number first

### Error: "Parameter count mismatch"
**Solution**: 
1. Count `{{1}}`, `{{2}}`, etc. in your template
2. Ensure you provide exact same number of parameters
3. Check parameter order matches template

## 📈 Next Steps: Production Integration

### Option 1: AWS Lambda
```python
# Trigger template on events
# - User signup → welcome_user
# - 24h before → appointment_reminder
# - Post-service → review_request
```

### Option 2: Scheduled Jobs
```python
# Daily cron job
# 1. Read bookings from DB/CSV
# 2. Filter appointments 24h away
# 3. Send reminders
```

### Option 3: Event-Driven
```python
# Real-time triggers
# - Booking created → Send confirmation
# - Booking updated → Send update
# - Review submitted → Send thank you
```

## 🎓 Learning Resources

- [WhatsApp Business API Docs](https://developers.facebook.com/docs/whatsapp)
- [Message Templates Guide](https://developers.facebook.com/docs/whatsapp/message-templates)
- [API Reference](https://developers.facebook.com/docs/whatsapp/cloud-api/reference)

## 💡 Pro Tips

1. **Template Approval**: Submit all templates at once to save time
2. **Test Thoroughly**: Use test mode extensively before going live
3. **Monitor Costs**: WhatsApp charges per conversation, not per message
4. **User Opt-in**: Always get explicit consent before sending marketing messages
5. **Timing**: Send reminders at appropriate times (not too early or late)
6. **Personalization**: Always use customer names and specific details

## 📞 Support

For issues:
- **App issues**: Check this guide and README.md
- **API issues**: Contact Meta Support
- **Template approval**: Meta Business Support

---

🎉 **You're Ready!** Start with Scenario 1 above and explore the features!
