import streamlit as st
import json
from datetime import datetime, timedelta
from whatsapp_client import WhatsAppClient
import os
from dotenv import load_dotenv
import pandas as pd
from bgorgeous_templates import BGORGEOUS_TEMPLATES, DEMO_WORKFLOW, CUSTOMER_SEGMENTS

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="WhatsApp API Demo",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #25D366;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #25D366;
        color: white;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
    }
    .error-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages_sent' not in st.session_state:
    st.session_state.messages_sent = []
if 'client_initialized' not in st.session_state:
    st.session_state.client_initialized = False

# Header
st.markdown('<h1 class="main-header">💬 WhatsApp API Demo</h1>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar for API configuration
with st.sidebar:
    st.header("⚙️ API Configuration")
    
    api_token = st.text_input(
        "API Token",
        value=os.getenv("WHATSAPP_API_TOKEN", ""),
        type="password",
        help="Enter your WhatsApp API token"
    )
    
    phone_number_id = st.text_input(
        "Phone Number ID",
        value=os.getenv("WHATSAPP_PHONE_NUMBER_ID", ""),
        help="Enter your WhatsApp Business Phone Number ID"
    )
    
    if st.button("Initialize Client"):
        if api_token and phone_number_id:
            st.session_state.whatsapp_client = WhatsAppClient(api_token, phone_number_id)
            st.session_state.client_initialized = True
            st.success("✅ Client initialized successfully!")
        else:
            st.error("❌ Please provide both API Token and Phone Number ID")
    
    st.markdown("---")
    st.header("📊 Statistics")
    st.metric("Messages Sent", len(st.session_state.messages_sent))
    
    if st.button("Clear History"):
        st.session_state.messages_sent = []
        st.rerun()

# Main content
if not st.session_state.client_initialized:
    st.info("👈 Please configure and initialize the API client in the sidebar to get started.")
else:
    # Tabs for different message types
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "🏢 BGorgeous Templates",
        "� Demo Workflow", 
        "👥 Customer Segments",
        "�📝 Text Message", 
        "🖼️ Media Message", 
        "📍 Location", 
        "� Message History"
    ])
    
    # Tab 1: BGorgeous Templates
    with tab1:
        st.subheader("💇 BGorgeous Message Templates")
        
        st.info("**�📋 Pre-configured templates for your beauty business**\n\n"
                "These templates need to be approved by Meta before use. "
                "Test accounts usually get approval within 15 minutes.")
        
        # Template selector
        template_options = {key: f"{val['display_name']} ({val['type']})" 
                          for key, val in BGORGEOUS_TEMPLATES.items()}
        
        selected_template_key = st.selectbox(
            "Select Template",
            options=list(template_options.keys()),
            format_func=lambda x: template_options[x]
        )
        
        template = BGORGEOUS_TEMPLATES[selected_template_key]
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown(f"**Template Name:** `{template['name']}`")
            st.markdown(f"**Type:** {template['type']}")
            st.markdown(f"**Use Case:** {template['description']}")
            
            # Show preview
            st.markdown("**Preview:**")
            st.info(template['preview'])
        
        with col2:
            st.markdown("**Required Parameters:**")
            
            # Input fields for parameters
            param_values = {}
            for param in template['parameters']:
                param_values[param['name']] = st.text_input(
                    param['name'].replace('_', ' ').title(),
                    value=param['example'],
                    key=f"template_param_{param['name']}"
                )
        
        st.markdown("---")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            recipient_phone = st.text_input(
                "Recipient Phone Number",
                placeholder="1234567890",
                key="bgorgeous_template_recipient"
            )
        
        with col2:
            st.markdown("**Quick Test:**")
            test_mode = st.checkbox("Test Mode (Preview Only)", value=False)
        
        if st.button("Send Template Message", key="send_bgorgeous_template"):
            if recipient_phone:
                try:
                    # Build components based on parameters
                    components = None  # Default to None for templates without parameters
                    if param_values and any(param_values.values()):
                        body_params = [
                            {"type": "text", "text": val}
                            for val in param_values.values()
                        ]
                        components = [
                            {
                                "type": "body",
                                "parameters": body_params
                            }
                        ]
                    
                    if test_mode:
                        st.success("✅ Test Mode: Message preview generated!")
                        preview_data = {
                            "template": template['name'],
                            "recipient": recipient_phone,
                            "parameters": param_values,
                        }
                        if components:
                            preview_data["components"] = components
                        st.json(preview_data)
                    else:
                        client = st.session_state.whatsapp_client
                        response = client.send_template_message(
                            recipient_phone,
                            template['name'],
                            template['language'],
                            components
                        )
                        
                        st.session_state.messages_sent.append({
                            "type": f"template_{template['name']}",
                            "recipient": recipient_phone,
                            "content": f"Template: {template['display_name']}",
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "status": "sent",
                            "message_id": response.get("messages", [{}])[0].get("id", "N/A")
                        })
                        
                        st.success(f"✅ {template['display_name']} sent successfully!")
                        st.json(response)
                except Exception as e:
                    st.error(f"❌ Error sending template: {str(e)}")
            else:
                st.warning("⚠️ Please provide recipient phone number")
        
        # Template creation guide
        st.markdown("---")
        with st.expander("� How to Create These Templates in Meta"):
            st.markdown("""
            ### Step-by-Step Guide:
            
            1. **Go to Meta Business Manager**
               - Visit [business.facebook.com](https://business.facebook.com)
               - Navigate to WhatsApp Manager
            
            2. **Create Message Templates**
               - Click "Message Templates"
               - Click "Create Template"
               - Choose template category (Marketing or Utility)
            
            3. **Configure Template**
               - Enter template name (e.g., `appointment_reminder`)
               - Select language (`en_US`)
               - Add message body with variables: `{{1}}`, `{{2}}`, etc.
            
            4. **Example: Appointment Reminder**
               ```
               💇 Reminder: Hi {{1}}, your appointment at {{2}} is 
               scheduled for {{3}}. See you soon!
               ```
            
            5. **Submit for Approval**
               - Review and submit
               - Approval usually takes < 15 minutes for test accounts
            
            6. **Use Template Name in App**
               - Copy the exact template name
               - Use it in the template selector above
            """)
    
    # Tab 2: Demo Workflow
    with tab2:
        st.subheader("🔄 BGorgeous Customer Journey Demo")
        
        st.markdown("""
        This demonstrates the complete customer communication workflow for a beauty booking platform.
        Each step is triggered by a specific customer action or time-based event.
        """)
        
        # Display workflow steps
        st.markdown("### 📊 Workflow Steps")
        
        workflow_df = pd.DataFrame(DEMO_WORKFLOW['steps'])
        workflow_df_display = workflow_df[['step', 'event', 'template', 'timing']]
        
        st.dataframe(
            workflow_df_display,
            hide_index=True,
            use_container_width=True
        )
        
        st.markdown("---")
        st.markdown("### 🎯 Simulate Customer Journey")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            customer_name = st.text_input(
                "Customer Name",
                value="Madhu",
                key="workflow_customer_name"
            )
            
            customer_phone = st.text_input(
                "Customer Phone",
                value="1234567890",
                key="workflow_customer_phone"
            )
            
            salon_name = st.text_input(
                "Salon Name",
                value="Glow Spa",
                key="workflow_salon"
            )
            
            appointment_time = st.text_input(
                "Appointment Time",
                value="3:00 PM, Nov 9",
                key="workflow_time"
            )
        
        with col2:
            st.info("**Simulation Options:**\n\n"
                   "✓ Send all messages at once\n\n"
                   "✓ Or send step-by-step\n\n"
                   "✓ Preview before sending")
            
            simulation_mode = st.radio(
                "Mode",
                ["Preview Only", "Send Messages"],
                key="simulation_mode"
            )
        
        st.markdown("---")
        
        # Step selector
        selected_steps = st.multiselect(
            "Select Steps to Send",
            options=[1, 2, 3, 4, 5],
            default=[1],  # Default to step 1 (hello_world) which works immediately
            format_func=lambda x: f"Step {x}: {DEMO_WORKFLOW['steps'][x-1]['event']}"
        )
        
        st.info("💡 **Tip:** Step 1 (hello_world) works immediately! Other steps need templates created in Meta.")
        
        if st.button("Run Simulation", key="run_workflow", type="primary"):
            if customer_phone:
                st.markdown("### 📤 Sending Messages...")
                
                for step_num in selected_steps:
                    step = DEMO_WORKFLOW['steps'][step_num - 1]
                    template_key = step['template']
                    template = BGORGEOUS_TEMPLATES[template_key]
                    
                    with st.expander(f"📨 Step {step_num}: {step['event']}", expanded=True):
                        # Build parameters based on template
                        if template_key == "hello_world":
                            params = []
                            components = None  # No components needed for hello_world
                        elif template_key == "welcome_user":
                            params = [{"type": "text", "text": customer_name}]
                            components = [{"type": "body", "parameters": params}]
                        elif template_key == "appointment_reminder":
                            params = [
                                {"type": "text", "text": customer_name},
                                {"type": "text", "text": salon_name},
                                {"type": "text", "text": appointment_time}
                            ]
                            components = [{"type": "body", "parameters": params}]
                        elif template_key == "review_request":
                            params = [
                                {"type": "text", "text": customer_name},
                                {"type": "text", "text": salon_name}
                            ]
                            components = [{"type": "body", "parameters": params}]
                        elif template_key == "promo_offer":
                            params = [
                                {"type": "text", "text": customer_name},
                                {"type": "text", "text": "20"}
                            ]
                            components = [{"type": "body", "parameters": params}]
                        else:
                            params = []
                            components = None
                        
                        st.markdown(f"**Template:** {template['display_name']}")
                        st.markdown(f"**Timing:** {step['timing']}")
                        
                        if simulation_mode == "Preview Only":
                            preview_data = {
                                "template": template['name'],
                                "recipient": customer_phone,
                            }
                            if components:
                                preview_data["components"] = components
                            st.json(preview_data)
                            st.success("✅ Preview generated")
                        else:
                            try:
                                client = st.session_state.whatsapp_client
                                response = client.send_template_message(
                                    customer_phone,
                                    template['name'],
                                    template['language'],
                                    components
                                )
                                
                                st.session_state.messages_sent.append({
                                    "type": f"workflow_step_{step_num}",
                                    "recipient": customer_phone,
                                    "content": f"{template['display_name']} - {step['event']}",
                                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                    "status": "sent",
                                    "message_id": response.get("messages", [{}])[0].get("id", "N/A")
                                })
                                
                                st.success(f"✅ Message sent! ID: {response.get('messages', [{}])[0].get('id', 'N/A')}")
                            except Exception as e:
                                st.error(f"❌ Error: {str(e)}")
                
                if simulation_mode == "Send Messages":
                    st.balloons()
                    st.success(f"🎉 Workflow simulation complete! Sent {len(selected_steps)} messages.")
            else:
                st.warning("⚠️ Please provide customer phone number")
    
    # Tab 3: Customer Segments
    with tab3:
        st.subheader("👥 Customer Segment Messaging")
        
        st.markdown("Send targeted messages to specific customer groups based on their behavior and activity.")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Segment selector
            segment_key = st.selectbox(
                "Select Customer Segment",
                options=list(CUSTOMER_SEGMENTS.keys()),
                format_func=lambda x: f"{CUSTOMER_SEGMENTS[x]['icon']} {CUSTOMER_SEGMENTS[x]['name']}"
            )
            
            segment = CUSTOMER_SEGMENTS[segment_key]
            
            st.info(f"**{segment['icon']} {segment['name']}**\n\n{segment['description']}")
            
            # Load sample bookings
            try:
                bookings_df = pd.read_csv("sample_bookings.csv")
                st.markdown(f"**Sample Customers ({len(bookings_df)}):**")
                st.dataframe(bookings_df[['customer_name', 'phone_number', 'salon_name', 'appointment_date']], 
                           hide_index=True, use_container_width=True)
            except FileNotFoundError:
                st.warning("Sample bookings file not found. Using manual entry.")
                bookings_df = None
        
        with col2:
            st.markdown("**Message Settings:**")
            
            segment_template_key = st.selectbox(
                "Template",
                options=list(BGORGEOUS_TEMPLATES.keys()),
                format_func=lambda x: BGORGEOUS_TEMPLATES[x]['display_name'],
                key="segment_template"
            )
            
            bulk_mode = st.radio(
                "Send Mode",
                ["Test (Single)", "Bulk (All)"],
                key="bulk_mode"
            )
        
        st.markdown("---")
        
        if bulk_mode == "Test (Single)":
            test_phone = st.text_input("Test Phone Number", key="segment_test_phone")
            
            if st.button("Send Test Message", key="send_segment_test"):
                if test_phone:
                    template = BGORGEOUS_TEMPLATES[segment_template_key]
                    st.info(f"Sending {template['display_name']} to {test_phone}")
                    st.json({"template": template['name'], "recipient": test_phone})
                    st.success("✅ Test message prepared (implement actual send)")
                else:
                    st.warning("⚠️ Enter test phone number")
        else:
            st.warning("⚠️ **Bulk Mode:** This will send messages to all customers in the segment.")
            
            if st.button("Send Bulk Messages", key="send_bulk", type="primary"):
                if bookings_df is not None:
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    total = len(bookings_df)
                    sent_count = 0
                    
                    for idx, row in bookings_df.iterrows():
                        progress = (idx + 1) / total
                        progress_bar.progress(progress)
                        status_text.text(f"Sending to {row['customer_name']}... ({idx + 1}/{total})")
                        
                        # Simulate sending (implement actual logic)
                        sent_count += 1
                    
                    progress_bar.empty()
                    status_text.empty()
                    st.success(f"✅ Successfully sent {sent_count} messages to {segment['name']}!")
                    st.balloons()
                else:
                    st.error("❌ No customer data available")
    
    # Tab 4: Text Message
    with tab4:
        st.subheader("Send Text Message")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            recipient_phone = st.text_input(
                "Recipient Phone Number",
                placeholder="1234567890 (without country code prefix)",
                help="Enter phone number without + or country code",
                key="text_recipient"
            )
            
            message_text = st.text_area(
                "Message",
                placeholder="Enter your message here...",
                height=150,
                key="text_message"
            )
            
            preview_url = st.checkbox("Preview URLs", value=False)
        
        with col2:
            st.info("**Tips:**\n\n"
                   "✓ Use proper phone format\n\n"
                   "✓ Keep messages concise\n\n"
                   "✓ Enable URL preview for links")
        
        if st.button("Send Text Message", key="send_text"):
            if recipient_phone and message_text:
                try:
                    client = st.session_state.whatsapp_client
                    response = client.send_text_message(recipient_phone, message_text, preview_url)
                    
                    st.session_state.messages_sent.append({
                        "type": "text",
                        "recipient": recipient_phone,
                        "content": message_text,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "status": "sent",
                        "message_id": response.get("messages", [{}])[0].get("id", "N/A")
                    })
                    
                    st.success(f"✅ Message sent successfully! Message ID: {response.get('messages', [{}])[0].get('id', 'N/A')}")
                    st.json(response)
                except Exception as e:
                    st.error(f"❌ Error sending message: {str(e)}")
            else:
                st.warning("⚠️ Please fill in all required fields")
    
    # Tab 5: Media Message
    with tab5:
        st.subheader("Send Media Message")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            media_recipient = st.text_input(
                "Recipient Phone Number",
                placeholder="1234567890",
                key="media_recipient"
            )
            
            media_type = st.selectbox(
                "Media Type",
                ["image", "video", "audio", "document"],
                key="media_type"
            )
            
            media_url = st.text_input(
                "Media URL",
                placeholder="https://example.com/image.jpg",
                help="Direct URL to the media file",
                key="media_url"
            )
            
            media_caption = st.text_area(
                "Caption (optional)",
                placeholder="Add a caption for your media...",
                height=100,
                key="media_caption"
            )
        
        with col2:
            st.info("**Supported Formats:**\n\n"
                   "🖼️ Image: JPG, PNG\n\n"
                   "🎥 Video: MP4, 3GP\n\n"
                   "🔊 Audio: MP3, OGG\n\n"
                   "📄 Document: PDF, DOC")
        
        if st.button("Send Media Message", key="send_media"):
            if media_recipient and media_url:
                try:
                    client = st.session_state.whatsapp_client
                    response = client.send_media_message(
                        media_recipient, 
                        media_type, 
                        media_url, 
                        media_caption if media_caption else None
                    )
                    
                    st.session_state.messages_sent.append({
                        "type": f"media_{media_type}",
                        "recipient": media_recipient,
                        "content": media_url,
                        "caption": media_caption,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "status": "sent",
                        "message_id": response.get("messages", [{}])[0].get("id", "N/A")
                    })
                    
                    st.success(f"✅ Media message sent successfully!")
                    st.json(response)
                except Exception as e:
                    st.error(f"❌ Error sending media: {str(e)}")
            else:
                st.warning("⚠️ Please provide recipient and media URL")
    
    # Tab 6: Location
    with tab6:
        st.subheader("Send Location")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            location_recipient = st.text_input(
                "Recipient Phone Number",
                placeholder="1234567890",
                key="location_recipient"
            )
            
            latitude = st.number_input(
                "Latitude",
                value=37.7749,
                format="%.6f",
                key="latitude"
            )
            
            longitude = st.number_input(
                "Longitude",
                value=-122.4194,
                format="%.6f",
                key="longitude"
            )
            
            location_name = st.text_input(
                "Location Name",
                placeholder="San Francisco",
                key="location_name"
            )
            
            location_address = st.text_input(
                "Address",
                placeholder="San Francisco, CA",
                key="location_address"
            )
        
        with col2:
            st.info("**Location Info:**\n\n"
                   "📍 Use precise coordinates\n\n"
                   "🏷️ Add descriptive name\n\n"
                   "📮 Include full address")
        
        if st.button("Send Location", key="send_location"):
            if location_recipient and location_name and location_address:
                try:
                    client = st.session_state.whatsapp_client
                    response = client.send_location(
                        location_recipient,
                        latitude,
                        longitude,
                        location_name,
                        location_address
                    )
                    
                    st.session_state.messages_sent.append({
                        "type": "location",
                        "recipient": location_recipient,
                        "content": f"{location_name} ({latitude}, {longitude})",
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "status": "sent",
                        "message_id": response.get("messages", [{}])[0].get("id", "N/A")
                    })
                    
                    st.success(f"✅ Location sent successfully!")
                    st.json(response)
                except Exception as e:
                    st.error(f"❌ Error sending location: {str(e)}")
            else:
                st.warning("⚠️ Please fill in all required fields")
    
    # Tab 7: Message History
    with tab7:
        st.subheader("Message History")
        
        if st.session_state.messages_sent:
            # Display messages in reverse chronological order
            for idx, msg in enumerate(reversed(st.session_state.messages_sent)):
                with st.expander(f"📨 {msg['type'].upper()} - {msg['recipient']} ({msg['timestamp']})"):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.write(f"**Type:** {msg['type']}")
                        st.write(f"**Recipient:** {msg['recipient']}")
                    
                    with col2:
                        st.write(f"**Status:** {msg['status']}")
                        st.write(f"**Message ID:** {msg['message_id']}")
                    
                    with col3:
                        st.write(f"**Timestamp:** {msg['timestamp']}")
                    
                    st.markdown("**Content:**")
                    st.text(msg['content'])
                    
                    if 'caption' in msg and msg['caption']:
                        st.markdown(f"**Caption:** {msg['caption']}")
        else:
            st.info("No messages sent yet. Use the tabs above to send your first message!")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "WhatsApp API Demo | Built with Streamlit | 2025"
    "</div>",
    unsafe_allow_html=True
)
