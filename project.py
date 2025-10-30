from smtplib import SMTP_SSL
from datetime import date
import csv
from email_validator import validate_email, EmailNotValidError
from email.message import EmailMessage
import smtplib
import getpass
import os
def isValid(email):
    valid=False
    try:
        email_info=validate_email(email,check_deliverability=True)
        email=email_info.normalized
        valid=True

    except EmailNotValidError as e:
        print(str(e))
    return valid

def create_email(my_email,recipient_email,subject,body):
    msg=EmailMessage()
    msg["From"]=my_email
    msg["To"]=recipient_email
    msg["Subject"]=subject
    msg.set_content(body)
    return msg

def send_mail(my_email,password,message):
    try:
        with smtplib.SMTP("smtp.gmail.com",587, timeout=10) as server:
            server.starttls()
            server.login(my_email,password)
            server.send_message(message)
        print("Email sent successfully")
        return True

    except smtplib.SMTPAuthenticationError:

        print("\nError: Invalid username or 16-digit App Password.")

        print("Please check your credentials and try again.")


    except TimeoutError:

        print("\nError: Connection timed out.")

        print("Check your internet connection and firewall settings (Port 587 might be blocked).")


    except smtplib.SMTPException as e:

        print(f"\nAn SMTP error occurred: {e}")

    except Exception as e:

        print(f"\nAn unexpected error occurred: {e}")
    return False

def log_action(recipient_mail,body,status):
    email_date=date.today()
    if os.path.exists("mail_log.csv"):
        with open("mail_log.csv","a") as file:
            writer = csv.DictWriter(file,fieldnames=["date","recipient","mail","status"])
            writer.writerow({"date": email_date, "recipient": recipient_mail, "mail": body, "status": status })
    else:
        with open("mail_log.csv", "w") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "recipient", "mail", "status"])
            writer.writeheader()
            writer.writerow({"date": email_date, "recipient": recipient_mail, "mail": body, "status": status})

def main():
    my_email=input("Your email: ").strip()
    while not isValid(my_email):
        my_email = input("Your email: ")

    recipient_email = input("Recipient's email: ").strip()
    while not isValid(recipient_email):
        recipient_email = input("Recipient's email: ")

    password=getpass.getpass("Your 16 digit App Password from Google: ")
    subject=input("Subject of the email: ").strip()
    body=input("This is the body of the email: ").strip(

    )

    message=create_email(my_email,recipient_email,subject,body)

    success=send_mail(my_email,password,message)
    if success:
        status="SUCCESS"
    else:
        status="FAILURE"
    log_action(recipient_email,body,status)


if __name__=="__main__":
    main()