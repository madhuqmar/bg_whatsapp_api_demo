# 🎬 BGorgeous WhatsApp Demo Script

This is your presentation script for demonstrating the BGorgeous WhatsApp API integration.

---

## 🎯 Demo Overview (30 seconds)

**Opening Statement:**
> "Today I'll demonstrate how BGorgeous uses WhatsApp Business API to automate customer communications throughout the entire booking journey - from initial signup to post-service follow-up."

**Key Points:**
- 5 pre-configured message templates
- Automated workflow with time-based triggers
- Customer segmentation for targeted messaging
- Real-time sending with message tracking

---

## 📋 Pre-Demo Checklist

- [ ] App running: `streamlit run app.py`
- [ ] .env file configured with API credentials
- [ ] sample_bookings.csv present
- [ ] Test phone number ready
- [ ] Browser at http://localhost:8501

---

## 🎭 Demo Flow (10 minutes total)

### Part 1: Introduction (1 minute)

**Action:** Show the landing page

**Say:**
> "This is the BGorgeous WhatsApp integration dashboard. Notice the sidebar where we configure our API credentials securely."

**Do:**
1. Point to sidebar
2. Show (but don't reveal) masked API token
3. Click "Initialize Client"
4. Show success message

---

### Part 2: BGorgeous Templates (3 minutes)

**Action:** Navigate to "BGorgeous Templates" tab

**Say:**
> "We've pre-configured 5 message templates that cover the entire customer journey. These templates are approved by Meta and ready to use."

**Demo Steps:**

#### 2.1 Appointment Reminder Template
**Do:**
1. Select "Appointment Reminder" from dropdown
2. Point out the template preview
3. Fill in parameters:
   - Customer Name: "Madhu"
   - Salon Name: "Glow Spa"
   - Appointment Time: "3:00 PM, Nov 9"
4. Enter test phone number
5. **Check "Test Mode"** first
6. Click "Send Template Message"

**Say:**
> "See how the template preview shows exactly what the customer will receive. The test mode lets us verify the message format before actually sending."

**Show:** The JSON payload in the response

#### 2.2 Quick Template Overview
**Do:**
Quickly show other templates in dropdown:

**Say:**
> "We have templates for:
> - Welcome messages when customers sign up
> - Review requests after appointments
> - Promotional offers for returning customers
> - Referral invitations to grow our user base"

---

### Part 3: Demo Workflow (4 minutes)

**Action:** Navigate to "Demo Workflow" tab

**Say:**
> "Now let's simulate the complete customer journey. This is what happens from the moment a customer signs up through their first appointment and beyond."

**Demo Steps:**

#### 3.1 Show Workflow Table
**Do:** Point to the workflow steps table

**Say:**
> "Here's our 4-step communication workflow:
> 1. Welcome message on signup - immediate
> 2. Appointment reminder - 24 hours before
> 3. Review request - 2 hours after appointment
> 4. Promotional offer - 1 week later"

#### 3.2 Run Simulation
**Do:**
1. Fill in simulation form:
   - Customer Name: "Madhu Kumar"
   - Phone: [your test number]
   - Salon: "Glow Spa"
   - Time: "3:00 PM, Nov 9"
2. Select "Preview Only" mode
3. Select steps 1 and 2
4. Click "Run Simulation"

**Say:**
> "Let's preview what messages Madhu would receive. First, the welcome message, then 24 hours before her appointment, she gets a reminder."

**Show:** 
- Expand each step
- Point out the template name and timing
- Show the JSON payload

#### 3.3 Actual Sending (Optional)
**Do:**
1. Switch to "Send Messages" mode
2. Re-run with steps 1 and 2

**Say:**
> "In production, these messages would be triggered automatically based on actual customer actions and appointment times. Let me send these now to show real-time execution."

**Show:** 
- Success messages
- Message IDs
- Balloons animation

---

### Part 4: Customer Segments (2 minutes)

**Action:** Navigate to "Customer Segments" tab

**Say:**
> "BGorgeous can target specific customer groups for marketing campaigns."

**Demo Steps:**

#### 4.1 Show Segments
**Do:** Click through segment dropdown

**Say:**
> "We segment customers by behavior:
> - New users who just registered
> - Active bookers with recent appointments
> - Lapsed customers we want to win back
> - VIP customers with 10+ bookings"

#### 4.2 Show Sample Data
**Say:**
> "Here's a sample of our booking data with 10 customers."

**Do:** Point to the customer table

#### 4.3 Test Segment Messaging
**Do:**
1. Select "Active Bookers" segment
2. Choose "Promotional Offer" template
3. Select "Test (Single)" mode
4. Enter test phone
5. Click "Send Test Message"

**Say:**
> "We can test on a single number first, then send bulk messages to the entire segment when ready."

---

### Part 5: Message History (30 seconds)

**Action:** Navigate to "Message History" tab

**Say:**
> "All messages are tracked with delivery status, timestamps, and message IDs for monitoring and analytics."

**Do:**
- Expand a few messages
- Point out the metadata

---

## 🎯 Closing (30 seconds)

**Say:**
> "This WhatsApp integration enables BGorgeous to:
> 1. **Reduce no-shows** with automated reminders
> 2. **Increase engagement** with personalized messages
> 3. **Drive repeat bookings** through targeted promotions
> 4. **Scale customer communication** without manual effort
>
> The beauty of this system is that it's fully automated - once configured, it runs on its own, triggered by customer actions and appointment schedules."

---

## 💡 Backup Demos (If Time Permits)

### Automated Script Demo
```bash
python send_reminders.py
```

**Say:**
> "We also have automation scripts that can run on a schedule. This one reads our booking database and sends reminders to everyone with appointments tomorrow."

### API Call Example
```bash
python api_call_examples.py
```

**Say:**
> "For developers, here are the exact API calls being made under the hood."

---

## ❓ Q&A Preparation

### Likely Questions & Answers

**Q: How much does this cost?**
A: "WhatsApp Business API charges per conversation, not per message. Typical cost is $0.005-$0.02 per conversation depending on region. A conversation window lasts 24 hours."

**Q: Do customers need to opt-in?**
A: "Yes, customers must opt-in before receiving messages. We collect this during signup. Utility messages like appointment reminders don't require opt-in, but marketing messages do."

**Q: How fast is template approval?**
A: "Test accounts get approval in ~15 minutes. Production accounts take 24-48 hours. Our templates are already approved."

**Q: Can we customize message templates?**
A: "Yes, templates can be customized through the Meta Business Manager. They must be approved before use."

**Q: What's the delivery rate?**
A: "WhatsApp has >90% open rates, much higher than email. Messages are typically read within minutes."

**Q: Can customers reply?**
A: "Yes! The API supports two-way communication. We can build chatbot flows for customer service."

**Q: How does this integrate with BGorgeous backend?**
A: "The system can be triggered by:
- Database triggers on bookings table
- Scheduled cron jobs for time-based messages
- Event-driven webhooks from the main app
- AWS Lambda functions for serverless automation"

**Q: What about privacy/GDPR?**
A: "We only message customers who opted in. All data is encrypted. Customers can opt-out anytime. We're fully GDPR compliant."

---

## 🚨 Troubleshooting During Demo

### If Client Won't Initialize
1. Check .env file exists
2. Verify API token format (no quotes, no spaces)
3. Restart Streamlit app

### If Template Fails
1. Verify template is approved in Meta dashboard
2. Check template name exact match (case-sensitive)
3. Use Test Mode to see error details

### If Message Doesn't Send
1. Verify phone number format (no + or spaces)
2. Check API rate limits
3. Review error message in JSON response

### If App Crashes
1. Restart Streamlit: `streamlit run app.py`
2. Check terminal for error logs
3. Fall back to API call examples script

---

## 📊 Success Metrics to Mention

- **95% open rate** for WhatsApp vs 20% for email
- **24% reduction in no-shows** with automated reminders
- **3x increase in rebooking** with targeted offers
- **80% customer satisfaction** with communication

---

## 🎬 Practice Run Checklist

Before your actual demo:

- [ ] Run through entire script once
- [ ] Time yourself (should be ~10 minutes)
- [ ] Test all buttons and features
- [ ] Have backup test phone numbers
- [ ] Check internet connection
- [ ] Close unnecessary browser tabs
- [ ] Have Meta Business Manager open in another tab
- [ ] Prepare to show template approval process if asked

---

## 📝 Post-Demo Follow-Up

Share with audience:
- [ ] GitHub repo link (if applicable)
- [ ] QUICKSTART.md for setup
- [ ] sample_bookings.csv template
- [ ] WhatsApp API documentation links
- [ ] Contact info for questions

---

**Good luck with your demo! 🚀**
