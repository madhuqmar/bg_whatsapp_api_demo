# ✅ Getting Started Checklist

Use this checklist to set up and verify your BGorgeous WhatsApp API Demo.

---

## 📋 Pre-Setup (Do These First)

### WhatsApp Business Account Setup
- [ ] Created Facebook Business Account at [business.facebook.com](https://business.facebook.com)
- [ ] Set up WhatsApp Business API access via [Meta for Developers](https://developers.facebook.com/)
- [ ] Obtained API Access Token (save securely)
- [ ] Obtained Phone Number ID from WhatsApp dashboard
- [ ] Verified test phone number in WhatsApp dashboard

### Development Environment
- [ ] Python 3.8 or higher installed (`python --version`)
- [ ] pip package manager available (`pip --version`)
- [ ] Git installed (optional, for version control)
- [ ] Text editor or IDE ready (VS Code, PyCharm, etc.)

---

## 🔧 Installation Checklist

### Step 1: Project Setup
- [ ] Navigated to project directory
- [ ] Created virtual environment: `python -m venv venv`
- [ ] Activated virtual environment:
  - [ ] macOS/Linux: `source venv/bin/activate`
  - [ ] Windows: `venv\Scripts\activate`
- [ ] Verified virtual environment is active (see `(venv)` in terminal)

### Step 2: Dependencies
- [ ] Installed packages: `pip install -r requirements.txt`
- [ ] Verified installation: `pip list` shows:
  - [ ] streamlit
  - [ ] requests
  - [ ] python-dotenv
  - [ ] pandas

### Step 3: Configuration
- [ ] Copied `.env.example` to `.env`: `cp .env.example .env`
- [ ] Opened `.env` file in editor
- [ ] Pasted API Token (without quotes)
- [ ] Pasted Phone Number ID (without quotes)
- [ ] Saved `.env` file
- [ ] Verified `.env` is in `.gitignore` (security check)

### Step 4: Verification
- [ ] All files present (run `ls` or `dir`):
  - [ ] app.py
  - [ ] whatsapp_client.py
  - [ ] bgorgeous_templates.py
  - [ ] send_reminders.py
  - [ ] api_call_examples.py
  - [ ] sample_bookings.csv
  - [ ] requirements.txt
  - [ ] .env (your created file)
  - [ ] Documentation files (5 .md files)

---

## 🎯 First Run Checklist

### Step 1: Launch Streamlit
- [ ] Ran command: `streamlit run app.py`
- [ ] Browser opened automatically at `http://localhost:8501`
- [ ] Or manually opened: [http://localhost:8501](http://localhost:8501)
- [ ] App loaded without errors
- [ ] Header displays: "💬 WhatsApp API Demo"

### Step 2: Initialize Client
- [ ] Opened sidebar (click hamburger menu if collapsed)
- [ ] Saw "⚙️ API Configuration" section
- [ ] API Token field shows masked value
- [ ] Phone Number ID field shows value
- [ ] Clicked "Initialize Client" button
- [ ] Saw green success message: "✅ Client initialized successfully!"
- [ ] No error messages appeared

### Step 3: Test Basic Function
- [ ] Navigated to "BGorgeous Templates" tab
- [ ] Dropdown shows 5 templates
- [ ] Selected "Appointment Reminder"
- [ ] Template preview displays correctly
- [ ] Parameter fields visible (Customer Name, Salon Name, etc.)

---

## 🧪 Testing Checklist

### Test 1: Preview Mode (No Sending)
- [ ] In BGorgeous Templates tab
- [ ] Selected "Appointment Reminder"
- [ ] Filled in test data:
  - [ ] Customer Name: "Test User"
  - [ ] Salon Name: "Test Salon"
  - [ ] Appointment Time: "3:00 PM, Nov 9"
- [ ] Entered test phone number
- [ ] **Checked "Test Mode (Preview Only)"**
- [ ] Clicked "Send Template Message"
- [ ] Saw success message (preview mode)
- [ ] JSON payload displayed
- [ ] No actual message sent (verified on phone)

### Test 2: Workflow Simulation
- [ ] Navigated to "Demo Workflow" tab
- [ ] Saw workflow table with 4 steps
- [ ] Filled in customer details
- [ ] Selected "Preview Only" mode
- [ ] Selected steps 1 and 2
- [ ] Clicked "Run Simulation"
- [ ] Both steps expanded and showed previews
- [ ] No errors occurred

### Test 3: Customer Segments
- [ ] Navigated to "Customer Segments" tab
- [ ] Dropdown shows 5 segments
- [ ] Sample bookings table displays 10 customers
- [ ] Selected "Active Bookers"
- [ ] Template dropdown shows all templates
- [ ] Test mode available

### Test 4: Message History
- [ ] Navigated to "Message History" tab
- [ ] Saw "No messages sent yet" or previous test messages
- [ ] If messages exist, can expand them
- [ ] Details display correctly (recipient, timestamp, etc.)

---

## 📱 Live Sending Checklist (Optional)

**⚠️ IMPORTANT: Only do this if templates are approved!**

### Before Live Testing
- [ ] Templates approved in Meta Business Manager
- [ ] Test phone number is your own number
- [ ] You have WhatsApp installed on test phone
- [ ] Phone has internet connection

### Live Test 1: Single Template
- [ ] In BGorgeous Templates tab
- [ ] Selected approved template
- [ ] Filled in your details
- [ ] Entered YOUR phone number
- [ ] **UNCHECKED "Test Mode"**
- [ ] Clicked "Send Template Message"
- [ ] Saw success message with Message ID
- [ ] **Checked phone - received WhatsApp message**
- [ ] Message format looks correct

### Live Test 2: Workflow (Your Phone)
- [ ] In Demo Workflow tab
- [ ] Entered your details and YOUR phone
- [ ] Selected "Send Messages" mode
- [ ] Selected step 1 only (to start small)
- [ ] Clicked "Run Simulation"
- [ ] Saw success message
- [ ] **Checked phone - received message**
- [ ] Message history updated

---

## 📝 Template Setup Checklist (Meta)

If templates aren't approved yet, do this:

### In Meta Business Manager
- [ ] Logged into [business.facebook.com](https://business.facebook.com)
- [ ] Navigated to WhatsApp Manager
- [ ] Clicked "Message Templates"

### Template 1: appointment_reminder
- [ ] Clicked "Create Template"
- [ ] Name: `appointment_reminder`
- [ ] Category: Utility
- [ ] Language: English (US)
- [ ] Body text:
```
💇 Reminder: Hi {{1}}, your appointment at {{2}} is scheduled for {{3}}. See you soon!
```
- [ ] Added sample values for {{1}}, {{2}}, {{3}}
- [ ] Submitted for approval
- [ ] Noted approval status

### Template 2: welcome_user
- [ ] Created template
- [ ] Name: `welcome_user`
- [ ] Category: Utility
- [ ] Body with {{1}} for customer name
- [ ] Submitted

### Template 3: review_request
- [ ] Created template
- [ ] Name: `review_request`
- [ ] Category: Utility
- [ ] Body with {{1}} and {{2}}
- [ ] Submitted

### Template 4: promo_offer
- [ ] Created template
- [ ] Name: `promo_offer`
- [ ] Category: **Marketing**
- [ ] Body with {{1}} and {{2}}
- [ ] Submitted

### Template 5: referral_invite
- [ ] Created template
- [ ] Name: `referral_invite`
- [ ] Category: **Marketing**
- [ ] Body with {{1}} and {{2}}
- [ ] Submitted

### Approval Tracking
- [ ] All 5 templates submitted
- [ ] Checked approval status (usually 15 min - 48h)
- [ ] All templates approved ✅
- [ ] Template names match exactly in app

---

## 🐛 Troubleshooting Checklist

### If App Won't Start
- [ ] Virtual environment activated?
- [ ] All dependencies installed? (`pip list`)
- [ ] No port conflicts? (Try `streamlit run app.py --server.port 8502`)
- [ ] Check terminal for error messages

### If Client Won't Initialize
- [ ] `.env` file exists in project root?
- [ ] API Token has no quotes or spaces?
- [ ] Phone Number ID is correct?
- [ ] Tried restarting app?

### If Messages Won't Send
- [ ] Client initialized successfully?
- [ ] Template name matches Meta exactly? (case-sensitive)
- [ ] Template approved in Meta?
- [ ] Phone number format correct?
- [ ] Check JSON response for error details

### If Test Mode Doesn't Work
- [ ] Checkbox actually checked?
- [ ] Page refreshed after check?
- [ ] Try unchecking and rechecking

---

## 📚 Learning Checklist

### Documentation Read
- [ ] Read INDEX.md (overview of docs)
- [ ] Read QUICKSTART.md (5-min guide)
- [ ] Skimmed README.md (full docs)
- [ ] Reviewed DEMO_SCRIPT.md (if presenting)
- [ ] Bookmarked PROJECT_SUMMARY.md (reference)

### Code Understanding
- [ ] Opened app.py in editor
- [ ] Reviewed whatsapp_client.py
- [ ] Checked bgorgeous_templates.py
- [ ] Understand basic flow

### API Knowledge
- [ ] Understand template concept
- [ ] Know what components are
- [ ] Familiar with message types
- [ ] Read WhatsApp API docs (at least basics)

---

## 🎯 Ready for Demo Checklist

### Preparation
- [ ] Practiced demo flow 2x
- [ ] Have DEMO_SCRIPT.md open
- [ ] Test phone number ready
- [ ] All templates approved
- [ ] App running smoothly
- [ ] No errors in recent tests

### Equipment
- [ ] Laptop/computer ready
- [ ] Browser with app open
- [ ] Phone for receiving test messages
- [ ] Internet connection stable
- [ ] Screen sharing tested (if remote)

### Backup Plan
- [ ] Have send_reminders.py ready
- [ ] Have api_call_examples.py ready
- [ ] Know how to restart app quickly
- [ ] Have Meta dashboard open in another tab

### Confidence
- [ ] Can initialize client without looking
- [ ] Know where each feature is
- [ ] Can handle common questions
- [ ] Ready to troubleshoot on the fly

---

## 🎉 Success Indicators

You're ready when:
- ✅ App starts without errors
- ✅ Client initializes successfully
- ✅ Test mode previews work
- ✅ Can send live message to yourself
- ✅ Message history tracks correctly
- ✅ All templates accessible
- ✅ Sample data loads properly
- ✅ Comfortable navigating all tabs

---

## 📞 If Stuck

### Check These First
1. Terminal error messages
2. Browser console (F12)
3. .env file format
4. Virtual environment active
5. All files present

### Get Help From
1. QUICKSTART.md troubleshooting section
2. README.md troubleshooting guide
3. Error messages (they're detailed!)
4. Meta WhatsApp API documentation
5. Streamlit documentation

---

## 🚀 Next Steps After Setup

Once everything works:
- [ ] Read full README.md
- [ ] Customize templates for your use case
- [ ] Add your own customer data
- [ ] Try automation scripts
- [ ] Plan production deployment
- [ ] Review security best practices

---

**Checklist Version:** 1.0  
**Last Updated:** November 8, 2025

**Print this checklist or keep it open while setting up!** ✅
