import os
from typing import Dict

import sendgrid
from sendgrid.helpers.mail import Email, Mail, Content, To
from agents import Agent, function_tool

@function_tool # decorator for json extract
def send_email(subject: str, html_body: str) -> Dict[str, str]:
    """Send an email with the given subject and HTML body."""
    sg = sendgrid.SendGridAPIClient(api_key=os.environ.get('SENDGRID_API_KEY'))
    from_email = Email("kailasmanoj@gmail.com")
    to_email = To(f"kailasmanoj03@gmail.com")
    content = Content("text/html", html_body) # body
    mail = Mail(from_email, to_email, subject, content).get() # structure mail
    response = sg.client.mail.send.post(request_body=mail) # sent mail
    print("Email response", response.status_code)
    return{"status":f"success"}

INSTRUCTIONS = """ou are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report. You should use your tool to send one email, providing the 
report converted into clean, well presented HTML with an appropriate subject line."""

email_agent = Agent(
    name= "Email agent",
    instructions=INSTRUCTIONS,
    tools=[send_email],
    model="gpt-4o-mini"
)