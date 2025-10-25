# In-built packages (Standard Library modules)
from typing import List, Optional

# External packages
from pydantic import BaseModel, Field

# Our Own Imports

class TrendingCompany(BaseModel):
    """Company trending in the news for further research"""
    name : str = Field(..., description = "Company name")
    ticker : str = Field(..., description = "Stock ticker symbol")
    reason_for_trending : str = Field(..., description = "Why this company is currently trending")

class TrendingCompaniesList(BaseModel):
    """List of companies selected as trending"""
    companies : List[TrendingCompany] = Field(..., description = "Trending companies for research")

class CompanyResearch(BaseModel):
    """Comprehensive research details on a company"""
    name : str = Field(..., description = "Company name")
    ticker : str = Field(..., description = "Stock ticker symbol")
    market_position : str = Field(..., description = "Current market position and competition")
    future_outlook : str = Field(..., description = "Projected growth and future outlook")
    financial_health : str = Field(..., description = "Summary of financial strength and key ratios")
    risks : str = Field(..., description = "Potential risks and vulnerabilities")
    investment_potential : str = Field(..., description = "Investment suitability and rationale")

class CompanyResearchList(BaseModel):
    """Detailed research results for all trending companies"""
    research_list : List[CompanyResearch] = Field(..., description = "Research reports")

class BestStockPick(BaseModel):
    """The top stock pick from the research analysis"""
    company_name : str = Field(..., description = "Name of the selected company")
    ticker : str = Field(..., description = "Ticker symbol of the selected company")
    reason_for_selection : str = Field(..., description = "Rationale behind selecting this company")

class ExcludedCompany(BaseModel):
    """Companies excluded from the final stock pick"""
    company_name : str = Field(..., description = "Name of the excluded company")
    ticker : str = Field(..., description = "Ticker symbol of the excluded company")
    reason_for_exclusion : str = Field(..., description = "Reason for exclusion")

class FinalResult(BaseModel):
    """The final decision with the selected stock and exclusions"""
    selected_company : BestStockPick = Field(..., description = "Selected best stock pick")
    excluded_companies : List[ExcludedCompany] = Field(..., description = "List of excluded companies with reasons")

class EmailContent(BaseModel):
    """Composed email content including subject and body"""
    subject : str = Field(description = "Subject line of the email")
    body : str = Field(description = "Body content of the email in HTML format. "
                    "Should include greeting and main content ONLY. "
                    "Do NOT include closing salutations, signatures, or contact details—these are added automatically."
    )
    recipient_name : str = Field(description = "Name of the recipient to personalize the greeting")
    recipient_email : str = Field(description = "Email address of the recipient")

class MobileNotificationContent(BaseModel):
    """Content to be sent as a mobile app push notification."""
    notification_text : str = Field(description = "Drafted content to be sent over as app notification.")
    
class MultiChannelContent(BaseModel):
    """
    Payload encapsulating both the email and mobile notification contents.
    Allows sending coordinated messages through multiple channels.
    """
    email_content : EmailContent = Field(..., description = "Full email content details")
    mobile_Notification : MobileNotificationContent = Field(..., description = "Mobile push notification content")

class SendEmailResponse(BaseModel):
    """Response after attempting to send an email"""
    status : str = Field(..., description = "Result status of the email sending operation, e.g., 'success' or 'failed'")
    error : Optional[str] = Field(None, description = "Error message if the email sending failed; None if successful")
    
class SendMobileAppResponse(BaseModel):
    """Response after attempting to send a mobile app notification"""
    status : str = Field(..., description = "Result status of the mobile notification sending, e.g., 'success' or 'failed'")
    error : Optional[str] = Field(None, description = "Error message if the notification sending failed; None if successful")
    
class FinalResponse(BaseModel):
    """Unified response of email and mobile notification delivery statuses."""
    email_status : SendEmailResponse = Field(..., description = "Status and details of the email sending operation")
    mobile_app_status : SendMobileAppResponse = Field(..., description = "Status and details of the mobile app notification sending operation")
