from email_validator import validate_email, EmailNotValidError
from email.message import EmailMessage
import smtplib
import getpass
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

def send_mail(message):
    ...

def main():
    my_email=input("Your email: ")
    while not isValid(my_email):
        my_email = input("Your email: ")

    recipient_email = input("Recipient's email: ")
    while not isValid(recipient_email):
        recipient_email = input("Recipient's email: ")
    password=getpass.getpass("Your 16 digit App Password from Google: ")
    subject=input("Subject of the email: ")
    body=input("This is the body of the email: ")
    message=create_email(my_email,recipient_email,subject,body)


if __name__=="__main__":
    main()