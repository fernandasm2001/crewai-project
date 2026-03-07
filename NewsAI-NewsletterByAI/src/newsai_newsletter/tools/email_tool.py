import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class EmailSenderInput(BaseModel):
    to_email: str = Field(description="Recipient email address")
    subject: str = Field(description="Email subject line")
    body: str = Field(description="Email body content (plain text or markdown)")


class EmailSenderTool(BaseTool):
    name: str = "Email Sender"
    description: str = (
        "Send a newsletter email to a recipient. "
        "Requires: recipient email, subject, and body content."
    )
    args_schema: Type[BaseModel] = EmailSenderInput

    def _run(self, to_email: str, subject: str, body: str) -> str:
        smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        smtp_port = int(os.getenv("SMTP_PORT", "587"))
        smtp_user = os.getenv("SMTP_USER")
        smtp_password = os.getenv("SMTP_PASSWORD")

        if not smtp_user or not smtp_password:
            return (
                "Error: SMTP credentials not configured. "
                "Set SMTP_USER and SMTP_PASSWORD in your .env file."
            )

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = smtp_user
        msg["To"] = to_email
        msg.attach(MIMEText(body, "plain"))

        try:
            with smtplib.SMTP(smtp_host, smtp_port) as server:
                server.starttls()
                server.login(smtp_user, smtp_password)
                server.sendmail(smtp_user, to_email, msg.as_string())
            return f"Newsletter sent successfully to {to_email}"
        except Exception as e:
            return f"Failed to send email: {str(e)}"
