import requests
import json
from typing import Optional, Dict, List, Any


class WhatsAppClient:
    """
    WhatsApp Business API Client for sending messages.
    
    This client supports:
    - Text messages
    - Media messages (image, video, audio, document)
    - Location messages
    - Template messages
    """
    
    def __init__(self, api_token: str, phone_number_id: str):
        """
        Initialize the WhatsApp API client.
        
        Args:
            api_token: Your WhatsApp Business API token
            phone_number_id: Your WhatsApp Business Phone Number ID
        """
        self.api_token = api_token
        self.phone_number_id = phone_number_id
        self.base_url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"
        self.headers = {
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        }
    
    def _make_request(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make a POST request to the WhatsApp API.
        
        Args:
            payload: The message payload
            
        Returns:
            API response as dictionary
            
        Raises:
            requests.exceptions.RequestException: If the request fails
        """
        try:
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload  # Use json parameter instead of data=json.dumps()
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            # Get detailed error message from response
            try:
                error_details = response.json()
                error_message = error_details.get('error', {}).get('message', str(e))
                raise Exception(f"{response.status_code} Error: {error_message}") from e
            except:
                raise e
    
    def send_text_message(
        self, 
        to: str, 
        text: str, 
        preview_url: bool = False
    ) -> Dict[str, Any]:
        """
        Send a text message.
        
        Args:
            to: Recipient's phone number (without + or country code prefix in some cases)
            text: Message text
            preview_url: Whether to show URL previews
            
        Returns:
            API response
        """
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": "text",
            "text": {
                "preview_url": preview_url,
                "body": text
            }
        }
        return self._make_request(payload)
    
    def send_media_message(
        self,
        to: str,
        media_type: str,
        media_url: str,
        caption: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send a media message (image, video, audio, or document).
        
        Args:
            to: Recipient's phone number
            media_type: Type of media ('image', 'video', 'audio', 'document')
            media_url: URL of the media file
            caption: Optional caption for the media
            
        Returns:
            API response
        """
        media_object = {"link": media_url}
        
        if caption and media_type in ["image", "video", "document"]:
            media_object["caption"] = caption
        
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": media_type,
            media_type: media_object
        }
        
        return self._make_request(payload)
    
    def send_location(
        self,
        to: str,
        latitude: float,
        longitude: float,
        name: str,
        address: str
    ) -> Dict[str, Any]:
        """
        Send a location message.
        
        Args:
            to: Recipient's phone number
            latitude: Location latitude
            longitude: Location longitude
            name: Name of the location
            address: Address of the location
            
        Returns:
            API response
        """
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": "location",
            "location": {
                "latitude": latitude,
                "longitude": longitude,
                "name": name,
                "address": address
            }
        }
        return self._make_request(payload)
    
    def send_template_message(
        self,
        to: str,
        template_name: str,
        language_code: str = "en_US",
        components: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """
        Send a template message.
        
        Args:
            to: Recipient's phone number
            template_name: Name of the approved template
            language_code: Language code (e.g., 'en_US', 'es_MX')
            components: Template components/parameters
            
        Returns:
            API response
        """
        template_payload = {
            "name": template_name,
            "language": {
                "code": language_code
            }
        }
        
        if components:
            template_payload["components"] = components
        
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "template",
            "template": template_payload
        }
        
        return self._make_request(payload)
    
    def send_interactive_button_message(
        self,
        to: str,
        body_text: str,
        buttons: List[Dict[str, str]],
        header_text: Optional[str] = None,
        footer_text: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send an interactive button message.
        
        Args:
            to: Recipient's phone number
            body_text: Main message text
            buttons: List of button dictionaries with 'id' and 'title'
            header_text: Optional header text
            footer_text: Optional footer text
            
        Returns:
            API response
        """
        interactive_payload = {
            "type": "button",
            "body": {"text": body_text},
            "action": {
                "buttons": [
                    {
                        "type": "reply",
                        "reply": {
                            "id": btn["id"],
                            "title": btn["title"]
                        }
                    }
                    for btn in buttons[:3]  # Maximum 3 buttons
                ]
            }
        }
        
        if header_text:
            interactive_payload["header"] = {"type": "text", "text": header_text}
        
        if footer_text:
            interactive_payload["footer"] = {"text": footer_text}
        
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": "interactive",
            "interactive": interactive_payload
        }
        
        return self._make_request(payload)
    
    def send_interactive_list_message(
        self,
        to: str,
        body_text: str,
        button_text: str,
        sections: List[Dict[str, Any]],
        header_text: Optional[str] = None,
        footer_text: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send an interactive list message.
        
        Args:
            to: Recipient's phone number
            body_text: Main message text
            button_text: Text for the list button
            sections: List of sections with rows
            header_text: Optional header text
            footer_text: Optional footer text
            
        Returns:
            API response
        """
        interactive_payload = {
            "type": "list",
            "body": {"text": body_text},
            "action": {
                "button": button_text,
                "sections": sections
            }
        }
        
        if header_text:
            interactive_payload["header"] = {"type": "text", "text": header_text}
        
        if footer_text:
            interactive_payload["footer"] = {"text": footer_text}
        
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": "interactive",
            "interactive": interactive_payload
        }
        
        return self._make_request(payload)
    
    def mark_message_as_read(self, message_id: str) -> Dict[str, Any]:
        """
        Mark a message as read.
        
        Args:
            message_id: The ID of the message to mark as read
            
        Returns:
            API response
        """
        payload = {
            "messaging_product": "whatsapp",
            "status": "read",
            "message_id": message_id
        }
        return self._make_request(payload)
