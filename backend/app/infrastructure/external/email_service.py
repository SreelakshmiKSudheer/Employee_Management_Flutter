import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings

class EmailService:
    """Service for sending emails"""
    
    @staticmethod
    async def send_email(to_email: str, subject: str, body: str):
        """Send email"""
        if not settings.SMTP_SERVER:
            return False
        
        try:
            message = MIMEMultipart()
            message["From"] = settings.SMTP_USER
            message["To"] = to_email
            message["Subject"] = subject
            
            message.attach(MIMEText(body, "html"))
            
            server = smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT)
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(message)
            server.quit()
            
            return True
        except Exception as e:
            print(f"Error sending email: {e}")
            return False
