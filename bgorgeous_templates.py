# BGorgeous WhatsApp Templates Configuration

BGORGEOUS_TEMPLATES = {
    "hello_world": {
        "name": "hello_world",
        "display_name": "Hello World (Demo - Works Now!)",
        "type": "Utility",
        "language": "en_US",
        "description": "Pre-approved template - works immediately for testing",
        "parameters": [],
        "preview": "Hello World! This is a test message from the WhatsApp Business API."
    },
    "welcome_user": {
        "name": "welcome_user",
        "display_name": "Welcome Message (Create in Meta)",
        "type": "Utility",
        "language": "en_US",
        "description": "Sent when a new customer registers",
        "parameters": [
            {"name": "customer_name", "example": "Madhu"}
        ],
        "preview": "Welcome to BGorgeous, {{customer_name}}! 💇✨ We're excited to help you discover amazing beauty services. Book your first appointment today!"
    },
    "appointment_reminder": {
        "name": "appointment_reminder",
        "display_name": "Appointment Reminder",
        "type": "Utility",
        "language": "en_US",
        "description": "Sent 24 hours before appointment",
        "parameters": [
            {"name": "customer_name", "example": "Madhu"},
            {"name": "salon_name", "example": "Glow Spa"},
            {"name": "appointment_time", "example": "3:00 PM, Nov 9"}
        ],
        "preview": "💇 Reminder: Hi {{customer_name}}, your appointment at {{salon_name}} is scheduled for {{appointment_time}}. See you soon!"
    },
    "review_request": {
        "name": "review_request",
        "display_name": "Feedback Request",
        "type": "Utility",
        "language": "en_US",
        "description": "Sent post-appointment for feedback",
        "parameters": [
            {"name": "customer_name", "example": "Madhu"},
            {"name": "salon_name", "example": "Glow Spa"}
        ],
        "preview": "Hi {{customer_name}}! 🌟 We hope you enjoyed your visit to {{salon_name}}. Please share your feedback to help us improve!"
    },
    "promo_offer": {
        "name": "promo_offer",
        "display_name": "Promotional Offer",
        "type": "Marketing",
        "language": "en_US",
        "description": "Sent 1 week after appointment",
        "parameters": [
            {"name": "customer_name", "example": "Madhu"},
            {"name": "discount_percent", "example": "20"}
        ],
        "preview": "✨ Special offer for {{customer_name}}! Enjoy {{discount_percent}}% off your next BGorgeous booking this weekend! 💆‍♀️"
    },
    "referral_invite": {
        "name": "referral_invite",
        "display_name": "Referral Invitation",
        "type": "Marketing",
        "language": "en_US",
        "description": "Encourage customers to refer friends",
        "parameters": [
            {"name": "customer_name", "example": "Madhu"},
            {"name": "reward_amount", "example": "₹500"}
        ],
        "preview": "Hey {{customer_name}}! 🎁 Invite your friends to BGorgeous & earn {{reward_amount}} rewards when they book! Share the beauty! 💕"
    }
}

DEMO_WORKFLOW = {
    "steps": [
        {
            "step": 1,
            "event": "Test message (hello_world - works now!)",
            "template": "hello_world",
            "trigger": "Demo/Testing",
            "timing": "Immediate"
        },
        {
            "step": 2,
            "event": "New customer registers (needs template creation)",
            "template": "welcome_user",
            "trigger": "User signup",
            "timing": "Immediate"
        },
        {
            "step": 3,
            "event": "24 hrs before appointment (needs template creation)",
            "template": "appointment_reminder",
            "trigger": "Appointment scheduled",
            "timing": "24 hours before"
        },
        {
            "step": 4,
            "event": "Post-appointment (needs template creation)",
            "template": "review_request",
            "trigger": "Appointment completed",
            "timing": "2 hours after"
        },
        {
            "step": 5,
            "event": "1 week later (needs template creation)",
            "template": "promo_offer",
            "trigger": "After review/feedback",
            "timing": "7 days after"
        }
    ]
}

CUSTOMER_SEGMENTS = {
    "new_users": {
        "name": "New Users",
        "description": "Customers who registered in the last 7 days",
        "icon": "🆕"
    },
    "active_bookers": {
        "name": "Active Bookers",
        "description": "Customers with bookings in the last 30 days",
        "icon": "⭐"
    },
    "lapsed_customers": {
        "name": "Lapsed Customers",
        "description": "No booking in the last 90 days",
        "icon": "😴"
    },
    "vip_customers": {
        "name": "VIP Customers",
        "description": "Customers with 10+ completed bookings",
        "icon": "👑"
    },
    "all_customers": {
        "name": "All Customers",
        "description": "All registered customers",
        "icon": "👥"
    }
}
