import smtplib
from email.mime.text import MIMEText
import imaplib

# Setup for email connection
smtp_server = 'smtp.example.com'
smtp_port = 587
imap_server = 'imap.example.com'
imap_port = 993
email_user = 'orders@example.com'
email_password = 'Coursera1000!'


def send_confirmation_email(client_email, client_name):
    """
    Connects to the SMTP server and sends an order confirmation email.

    Args:
        client_email (str): The recipient's email address.
        client_name (str): The recipient's name.
    """
    print("Connecting to SMTP server to send confirmation email...")
    try:
        # Create the email message
        subject = "Order Confirmation"
        body = f"Thank you for your order, {client_name}!"

        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = email_user
        msg['To'] = client_email

        # Establish a connection to the SMTP server
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            # Start TLS for security
            server.starttls()
            # Login to the email account
            server.login(email_user, email_password)
            # Send the email
            server.sendmail(email_user, [client_email], msg.as_string())

        print(f"Sent confirmation email to {client_name}!")

    except smtplib.SMTPException as e:
        print(f"Error sending email: {e}")
    except Exception as e:
        print(f"An unexpected error occurred during email sending: {e}")


def check_new_messages(client_email, client_name):
    """
    Connects to the IMAP server and checks for unread emails from the customer.

    Args:
        client_email (str): The customer's email address to check for.
        client_name (str): The customer's name for the output message.
    """
    print("\nConnecting to IMAP server to check for new messages...")
    try:
        # Connect to the IMAP server
        mail = imaplib.IMAP4_SSL(imap_server, imap_port)

        # Login to the email account
        mail.login(email_user, email_password)

        # Select the inbox to search for emails
        mail.select("inbox")

        # Search for unread emails from the specific customer
        status, messages = mail.search(None, f'(UNSEEN FROM "{client_email}")')

        if status == "OK":
            message_ids = messages[0].split()
            if message_ids:
                print(f"New message from {client_name}!")
            else:
                print("No new messages yet.")
        else:
            print("Failed to search for emails.")

        # Logout from the server
        mail.logout()

    except imaplib.IMAP4.error as e:
        print(f"IMAP Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred during email checking: {e}")


if __name__ == "__main__":
    client_email = "john.smith@example.com"
    client_name = "John Smith"
    
    # 1. Send the order confirmation email
    send_confirmation_email(client_email, client_name)

    # 2. Check for any new messages from the customer
    check_new_messages(client_email, client_name)