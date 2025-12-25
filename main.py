# Email automation script example:
import smtplib
# Replace with your email provider's SMTP server and your credentials
smtp_server = "smtp.your_email_provider.com"
smtp_port = 587 # Or the appropriate port for your provider
sender_email = "your_email@example.com"
sender_password = "your_password"

receiver_email = "recipient@example.com"
message = f"""\
Subject: Hello from Python

This is a test email sent from Python."""

try:
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls() # Secure the connection
    server.login(sender_email, sender_password)
    server.sendmail(sender_email, receiver_email, message)
    print("Email sent successfully!")
except Exception as e:
    print(f"Error sending email: {e}")
finally:
    server.quit()
"""-----------------------------------------------------------------"""

# Constructing email messages with MIMEText:
from email.mime.text import MIMEText
# 1. Create the MIMEText object with the email body
message = MIMEText("This is the email body.")

# 2. Set the email headers like a dictionary
# The 'Subject' header defines the email's subject line.
message['Subject'] = "Your Custom Subject Here"

# The 'From' header specifies the sender's email address.
message['From'] = "sender@example.com"

# The 'To' header specifies the recipient's email address.
message['To'] = "recipient@example.com"

# Once configured, this 'message' object can be sent using server.send_message(message)
# from your smtplib.SMTP connection.
"""------------------------------------------------------------------"""
# Fetching and managing Emails with imalib:
import imaplib

# Replace with your email provider's IMAP server and your credentials
imap_server = "imap.your_email_provider.com"
imap_port = 993 # Or the appropriate port for your provider
email_address = "your_email@example.com"
email_password = "your_password"

try:
    mail = imaplib.IMAP4_SSL(imap_server, imap_port)
    mail.login(email_address, email_password)
    mail.select("Inbox")

    status, messages = mail.search(None, "UNSEEN")
    if status == "OK":
        for num in messages[0].split():
   # Fetch the complete email data
   # (including headers and body) for each message
   # The data is fetched in RFC822 format, a text message standard
            status, data = mail.fetch(num, "(RFC822)")
            if status == "OK":
                # Process the email data (data[0][1]) here
                print("Fetched an unread email")
    else:
        print("Error searching for unread emails")

except Exception as e:
    print(f"Error fetching emails: {e}")
finally:
    # Close the connection and log out of the mail server
    mail.close()
    mail.logout()