import smtplib
from email.message import EmailMessage
from config import EMAIL, PASSWORD


def send_email(to, subject, body):

    msg = EmailMessage()

    msg["From"] = EMAIL
    msg["To"] = to
    msg["Subject"] = subject

    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL, PASSWORD)
        smtp.send_message(msg)

    return "Email Sent Successfully!"