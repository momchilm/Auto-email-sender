from email.message import EmailMessage

import pytest
from email_validator import EmailNotValidError
from datetime import date
from project import isValid, create_email, send_mail, log_action

def test_isValid():
    assert isValid("abc@gmail.com")== True
    assert isValid("abc")==False
    assert isValid("abc@gmail,com") == False

def test_create():
    sender = "abc@gmail.com"
    recipient = "123@gmail.com"
    subject = "test"
    body = "demo of pytest"

    msg = create_email(sender, recipient, subject, body)
    assert msg["From"] == sender
    assert msg["To"] == recipient
    assert msg["Subject"] == subject
    assert msg.get_content() == body

#def test_mail_send():  Function mocking

def test_log_action(tmp_path):
    temp_file= tmp_path/ "test_log.csv"
    recipient="abc@gmail.com"
    mail="demo pytest for logger"
    status="SUCCESS"
    todays = date.today()
    log_action(recipient,mail,status,filename=str(temp_file))
    expected_content=(
        "date,recipient,mail,status\r\n"
        f"{todays},{recipient},{mail},{status}\r\n"
    )
    actual_content=temp_file.read_text(encoding="utf-8")
    assert actual_content== expected_content
    assert len(list(tmp_path.iterdir()))==1
