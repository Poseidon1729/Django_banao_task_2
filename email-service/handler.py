import json
import smtplib
from email.message import EmailMessage
import os

def send_email(event, context):
    try:
        print("Received event:", event)
        body = json.loads(event['body'])
        receiver_email = body.get('receiver_email')
        subject = body.get('subject')
        body_text = body.get('body_text')

        if not receiver_email or not subject or not body_text:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Missing required fields"})
            }

        msg = EmailMessage()
        msg['From'] = os.environ['EMAIL_HOST_USER']
        msg['To'] = receiver_email
        msg['Subject'] = subject
        msg.set_content(body_text)

        print("Connecting to SMTP server...")
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(os.environ['EMAIL_HOST_USER'], os.environ['EMAIL_HOST_PASSWORD'])
            server.send_message(msg)
        print("Email sent successfully!")

        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Email sent successfully"})
        }

    except Exception as e:
        print("Error:", str(e))
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
