"""Gmail SMTP email sending functionality"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from pathlib import Path

# Load .env from the same directory as this file — not cwd
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
FROM_NAME = os.getenv("FROM_NAME", "A2R Software Solutions")


class EmailSender:
    def __init__(self):
        self.gmail_address = GMAIL_ADDRESS
        self.app_password = GMAIL_APP_PASSWORD
        self.from_name = FROM_NAME

    def _validate_email(self, email: str) -> bool:
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))

    async def send_single_email(self, email_data: dict):
        """Send a single email via Gmail SMTP"""

        to_email = email_data.get("to_email")
        to_name = email_data.get("to_name", "")
        subject = email_data.get("subject")
        text_content = email_data.get("text_content")

        if not self._validate_email(to_email):
            raise Exception(f"Invalid recipient email: {to_email}")

        # ✅ Add this debug print to confirm credentials are loading
        print(f"[DEBUG] Gmail: {self.gmail_address}, Password set: {bool(self.app_password)}")

        if not self.gmail_address or not self.app_password:
            raise Exception("Gmail credentials not configured in .env")

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = f"{self.from_name} <{self.gmail_address}>"
        msg["To"] = f"{to_name} <{to_email}>" if to_name else to_email

        msg.attach(MIMEText(text_content, "plain"))

        html_content = email_data.get("html_content")
        if html_content:
            msg.attach(MIMEText(html_content, "html"))

        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.ehlo()
                server.starttls()
                server.login(self.gmail_address, self.app_password)
                server.sendmail(
                    self.gmail_address,
                    to_email,
                    msg.as_string()
                )

            return {"success": True, "status": "sent"}

        except smtplib.SMTPAuthenticationError:
            raise Exception("Gmail authentication failed — check your App Password")
        except smtplib.SMTPException as e:
            raise Exception(f"Gmail SMTP error: {str(e)}")