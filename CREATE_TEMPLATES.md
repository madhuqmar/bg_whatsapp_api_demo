# 🎯 Create BGorgeous Templates in Meta - Step by Step

Your API is working! Now you just need to create the templates.

## ✅ Current Status
- **API**: Working perfectly ✓
- **hello_world template**: Available and working ✓
- **BGorgeous templates**: Need to be created ⏳

---

## 📝 Template Creation Steps

### 1. Access Meta Business Manager

1. Go to https://business.facebook.com
2. Select your business account
3. Click **WhatsApp Manager** in left sidebar
4. Click **Message Templates**

### 2. Create Template: appointment_reminder

**Click "Create Template"**

**Basic Information:**
- Template Name: `appointment_reminder`
- Category: **Utility**
- Languages: English (US)

**Message Content:**
```
💇 Reminder: Hi {{1}}, your appointment at {{2}} is scheduled for {{3}}. See you soon!
```

**Sample Values** (for review):
- {{1}}: `Madhu`
- {{2}}: `Glow Spa`
- {{3}}: `3:00 PM, Nov 9`

**Click "Submit"** → Wait for approval

---

### 3. Create Template: welcome_user

**Click "Create Template"**

**Basic Information:**
- Template Name: `welcome_user`
- Category: **Utility**
- Languages: English (US)

**Message Content:**
```
Welcome to BGorgeous, {{1}}! 💇✨ We're excited to help you discover amazing beauty services. Book your first appointment today!
```

**Sample Values:**
- {{1}}: `Madhu`

**Click "Submit"**

---

### 4. Create Template: review_request

**Click "Create Template"**

**Basic Information:**
- Template Name: `review_request`
- Category: **Utility**
- Languages: English (US)

**Message Content:**
```
Hi {{1}}! 🌟 We hope you enjoyed your visit to {{2}}. Please share your feedback to help us improve!
```

**Sample Values:**
- {{1}}: `Madhu`
- {{2}}: `Glow Spa`

**Click "Submit"**

---

### 5. Create Template: promo_offer

**Click "Create Template"**

**Basic Information:**
- Template Name: `promo_offer`
- Category: **Marketing** ⚠️ (Important: Marketing, not Utility)
- Languages: English (US)

**Message Content:**
```
✨ Special offer for {{1}}! Enjoy {{2}}% off your next BGorgeous booking this weekend! 💆‍♀️
```

**Sample Values:**
- {{1}}: `Madhu`
- {{2}}: `20`

**Click "Submit"**

---

### 6. Create Template: referral_invite

**Click "Create Template"**

**Basic Information:**
- Template Name: `referral_invite`
- Category: **Marketing**
- Languages: English (US)

**Message Content:**
```
Hey {{1}}! 🎁 Invite your friends to BGorgeous & earn {{2}} rewards when they book! Share the beauty! 💕
```

**Sample Values:**
- {{1}}: `Madhu`
- {{2}}: `₹500`

**Click "Submit"**

---

## ⏰ Approval Timeline

- **Test/Sandbox accounts**: ~15 minutes
- **Production accounts**: 24-48 hours
- **Check status**: WhatsApp Manager → Message Templates

---

## 🧪 Testing After Approval

Once templates are approved, test with this command:

```bash
python3 quick_demo.py
```

Or use the Streamlit app:
1. Open http://localhost:8501
2. Go to "BGorgeous Templates" tab
3. Select template from dropdown
4. Fill in parameters
5. Send!

---

## 💡 Important Notes

### Variable Format
- Use `{{1}}`, `{{2}}`, `{{3}}` etc. for variables
- Must be sequential (can't skip numbers)
- Match parameter count exactly when sending

### Template Names
- Must be lowercase
- Use underscores, not spaces
- Must match exactly in app (case-sensitive)

### Categories
- **Utility**: Reminders, confirmations, updates
- **Marketing**: Promotions, offers, referrals

### Testing Before Approval
- Use `hello_world` for immediate testing
- It's pre-approved and works now!

---

## 🚀 While You Wait for Approval

### Demo with hello_world:
```bash
python3 quick_demo.py
```

### Or modify app temporarily:
In the Streamlit app's BGorgeous Templates tab, you can manually enter:
- Template Name: `hello_world`
- Leave parameters empty
- Send to test!

---

## ✅ Verification Checklist

After creating templates:

- [ ] All 5 templates created
- [ ] Template names match exactly:
  - [ ] `appointment_reminder`
  - [ ] `welcome_user`
  - [ ] `review_request`
  - [ ] `promo_offer`
  - [ ] `referral_invite`
- [ ] Correct category (Utility vs Marketing)
- [ ] Language: en_US
- [ ] Sample values provided
- [ ] Submitted for review
- [ ] Approval status checked

---

## 🎉 Once Approved

All features in the Streamlit app will work:
- ✅ BGorgeous Templates tab (all 5 templates)
- ✅ Demo Workflow tab (complete customer journey)
- ✅ Customer Segments tab (bulk messaging)
- ✅ Automation scripts (send_reminders.py)

---

**Your API credentials are working perfectly!** 🎊  
Just need to create the templates and you're ready to demo!
