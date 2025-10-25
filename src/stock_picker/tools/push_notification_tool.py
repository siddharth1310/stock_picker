# In-built packages (Standard Library modules)
import os
import requests
from typing import Type
from pydantic import BaseModel, Field

# External packages
from crewai.tools import BaseTool

# Our Own Imports

class PushNotification(BaseModel):
    """A message to be sent to the user"""
    notification_content : str = Field(..., description = "The message to be sent to the user.")

class PushNotificationTool(BaseTool):
    name : str = "Send a Push Notification"
    description : str = ("This tool is used to send a push notification to the user.")
    
    args_schema : Type[BaseModel] = PushNotification

    def _run(self, notification_content : str) -> str:
        # Retrieve Pushover API credentials from environment variables
        pushover_user = os.getenv("PUSHOVER_USER")  # Get the Pushover user key
        pushover_token = os.getenv("PUSHOVER_TOKEN")  # Get the Pushover API token
        
        # Define the Pushover API URL for sending messages
        pushover_url = "https://api.pushover.net/1/messages.json"
        
        message_text = notification_content
        
        # Print the message that will be sent
        print(f"Push : {message_text}")
        
        # Create the payload for the Pushover API request
        payload = {
            "user" : pushover_user,  # The Pushover user key 
            "token" : pushover_token,  # The Pushover API token
            "message" : message_text  # The message content to be sent
            }
        
        # Send a POST request to the Pushover API to deliver the message
        requests.post(pushover_url, data = payload)
        
        return '{"notification": "ok"}'
