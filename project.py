from smtplib import SMTP_SSL
from datetime import date
import csv
from email_validator import validate_email, EmailNotValidError
from email.message import EmailMessage
import smtplib
import getpass
import os
import argparse

def isValid(email):
    valid=False
    try:
        email_info=validate_email(email,check_deliverability=False) #checks the server if valid not only the regex, but send_mail provides check
        email=email_info.normalized
        valid=True

    except EmailNotValidError as e:
        print(str(e))
    return valid

def create_email(my_email,recipient_email,subject,body):
    try:
        msg=EmailMessage()
        msg["From"]=my_email
        msg["To"]=recipient_email
        msg["Subject"]=subject
        msg.set_content(body)
        return msg
    except Exception as e:
        print(e)
        print("Error during the composing of the email occurred")


def send_mail(my_email,password,message,is_test_mode):
    if is_test_mode:
       print(f"-- SIMULATION --")
       print(f"Email to: {message["To"]}")
       print(f"Subject: {message["Subject"]}")
       print(f"Content: {message.get_content()}")
       print("\n")
       print(f"Email to be sent to: {message["To"]}\nwith content: '{message.get_content()}'")
       confirm = input("Do you confirm: type 'Y'/'N'\n")
       if confirm.lower() == "y":
           print("Email sent successfully")
           return True
       elif confirm.lower() == "n":
           print("Email declined")
           return False
       else:
           print("Process interrupted by user please start over:")
           return False

    else:
        try:
            with smtplib.SMTP("smtp.gmail.com",587, timeout=10) as server:
                server.starttls()
                server.login(my_email,password)
                print(f"Email to be sent to: {message["To"]}\nwith content: '{message.get_content()}'")
                confirm=input("Do you confirm: type 'Y'/'N'\n")
                if confirm.lower()=="y":
                    server.send_message(message)
                    print("Email sent successfully")
                    return True
                elif confirm.lower()=="n":
                    print("Email declined")
                    return False
                else:
                    print("Process interrupted by user please start over:")
                    return False


        except smtplib.SMTPAuthenticationError:

            print("\nError: Invalid username or 16-digit App Password.")

            print("Please check your credentials and try again.")


        except TimeoutError:

            print("\nError: Connection timed out.")

            print("Check your internet connection and firewall settings (Port 587 might be blocked).")


        except smtplib.SMTPException as e:

            print(f"\nAn SMTP error occurred: {e}")
            print(f"Some public Wi-Fis do not allow to connect to the SMTP server")

        except Exception as e:

            print(f"\nAn unexpected error occurred: {e}")
        return False
# test mode ready the log is combined of all modes
def log_action(recipient_mail,body,status,filename="mail_log.csv"):
    email_date=date.today()
    file_exist=os.path.exists(filename)
    if file_exist and os.path.getsize(filename)>0:
        with open(filename,"a", newline="") as file:
            writer = csv.DictWriter(file,fieldnames=["date","recipient","mail","status"])
            writer.writerow({"date": email_date, "recipient": recipient_mail, "mail": body, "status": status })
    else:
        with open(filename, "w") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "recipient", "mail", "status"])
            writer.writeheader()
            writer.writerow({"date": email_date, "recipient": recipient_mail, "mail": body, "status": status})

def main():

    parser=argparse.ArgumentParser(description="Email notifier with python.")
    parser.add_argument("--test", action="store_true", help="Run in demo mode without actually sending the email.")
    args=parser.parse_args()
#python project.py --test tag for test mode
    is_test_mode=args.test

    my_email=input("Your email: ").strip()
    while not isValid(my_email):
        my_email = input("Your email: ")

    recipient_email = input("Recipient's email: ").strip()
    while not isValid(recipient_email):
        recipient_email = input("Recipient's email: ")
    password=""
    if not is_test_mode:
        password=getpass.getpass("Your 16 digit App Password from Google: ")
    else:
        print("----TEST MODE ACTIVE----")
        print("Skipping the 16-digit password input as requested by --test flag.")
    subject=input("Subject of the email: ").strip()
    body=input("This is the body of the email: ").strip(

    )

    message=create_email(my_email,recipient_email,subject,body)

    success=send_mail(my_email,password,message,is_test_mode)
    if success:
        status="SUCCESS"
    else:
        status="FAILURE"
    log_action(recipient_email,body,status,filename="mail_log.csv")


if __name__=="__main__":
    main()