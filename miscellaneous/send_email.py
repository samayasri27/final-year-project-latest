
import smtplib, ssl, os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

sender_email = os.environ.get('GMAIL_USER')
receiver_email = 'avenger6202@gmail.com'
password = os.environ.get('GMAIL_APP_PASSWORD')

print(f"GMAIL_USER: {sender_email}")
print(f"GMAIL_APP_PASSWORD: {password}")

if not sender_email or not password:
    print("Error: GMAIL_USER or GMAIL_APP_PASSWORD environment variable not set.")
    exit(1)

message = MIMEMultipart('alternative')
message['Subject'] = 'Test Mail'
message['From'] = sender_email
message['To'] = receiver_email

text = 'This is a test mail.'
part1 = MIMEText(text, 'plain')
message.attach(part1)

context = ssl.create_default_context()
try:
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as server:
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message.as_string())
    print("Email sent successfully!")
except Exception as e:
    print(f"Error sending email: {e}")
