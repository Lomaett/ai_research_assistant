import os
import smtplib
import logging
from agents import Agent, function_tool
from ai_agents import MODEL_CONFIG 
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@function_tool
def send_email(subject: str, body: str, receiver: str):
    # Configuration - Use an App Password, not your login password
    logger.info("Preparing to send email...")
    smtp_server = "smtp.gmail.com"
    port = 587
    sender = "your_email@gmail.com"
    password = "your_app_specific_password"
    receiver = "receiver@example.com"

    # Create message
    logger.info("Creating email message...")
    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    # Send
    try:
        with smtplib.SMTP(smtp_server, port) as server:
            server.starttls()
            server.login(sender, password)
            server.send_message(msg)
            logger.info("Email sent successfully!")
    except Exception as e:
        logger.error(f"Error occurred while sending email: {e}")


instructions = """
You are an email agent that can send emails using the send_email function.
Use the send_email function to send an email when needed.
"""

email_agent = Agent(
    name="EmailAgent",
    instructions=instructions, 
    tools=[send_email],
    model=MODEL_CONFIG["model"]
    )