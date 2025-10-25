# In-built packages (Standard Library modules)
import os
from typing import Dict, Type

# External packages
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

# Our Own Imports


"""
Configuration for email signature and sender details
"""

EMAIL_SIGNATURE = {
    "sender_name" : "AI Investment Research Team",
    "sender_title" : "Senior Investment Analyst",
    "company_name" : "StockPicker AI",
    "contact_email" : "research@stockpicker.ai",
    "contact_phone" : "+1 (555) 123-4567",
    "website" : "www.stockpicker.ai"
    }

def get_email_signature_html() -> str:
    """Returns formatted HTML email signature"""
    return f"""
    <br><br>
    <div style="margin-top: 30px; padding-top: 20px; border-top: 2px solid #21808d; font-family: Arial, sans-serif;">
        <p style="margin: 5px 0; color: #1f2121;"><strong>{EMAIL_SIGNATURE['sender_name']}</strong></p>
        <p style="margin: 5px 0; color: #626c71; font-size: 14px;">{EMAIL_SIGNATURE['sender_title']}</p>
        <p style="margin: 5px 0; color: #626c71; font-size: 14px;">{EMAIL_SIGNATURE['company_name']}</p>
        <p style="margin: 10px 0 5px 0; color: #626c71; font-size: 13px;">
            📧 <a href="mailto:{EMAIL_SIGNATURE['contact_email']}" style="color: #21808d; text-decoration: none;">{EMAIL_SIGNATURE['contact_email']}</a>
        </p>
        <p style="margin: 5px 0; color: #626c71; font-size: 13px;">
            📞 {EMAIL_SIGNATURE['contact_phone']}
        </p>
        <p style="margin: 5px 0; color: #626c71; font-size: 13px;">
            🌐 <a href="https://{EMAIL_SIGNATURE['website']}" style="color: #21808d; text-decoration: none;">{EMAIL_SIGNATURE['website']}</a>
        </p>
    </div>
    """

class SendEmailInputs(BaseModel):
    """Schema for sending email inputs"""
    subject : str = Field(..., description = "Subject line for the email")
    recipient_email : str = Field(..., description = "Email address to which the email should be sent")
    html_content : str = Field(..., description = "HTML content of the email")

class SendMail(BaseTool):
    name : str = "Send email via SendGrid"
    description : str = "This tool is used to send an email using the SendGrid service."
    args_schema : Type[BaseModel] = SendEmailInputs

    def _run(self, subject : str, recipient_email : str, html_content : str) -> Dict[str, str]:
        try:
            # Initialize the SendGrid client using the API key from the environment
            sg = SendGridAPIClient(api_key = os.getenv("SENDGRID_API_KEY"))
            
            # Set the verified sender email address (must be verified in your SendGrid dashboard)
            from_email = os.getenv("SENDGRID_MAIL_SENDER")
            
            # Set the recipient email address (the person who will receive the email)
            to_email = recipient_email
            
            # ✅ Append signature to email body
            complete_html_content = html_content + get_email_signature_html()
            
            # Create the email message
            message = Mail(from_email = from_email, 
                           to_emails = to_email, 
                           subject = subject, 
                           html_content = complete_html_content)
            
            # Send the email
            sg.send(message)
            
            # Return a success response
            return {"status" : "success"}
        except Exception as e:
            return {"status" : "failed", "error" : str(e)}
