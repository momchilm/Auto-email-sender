# Python Email Notifier

#### Video Demo: <URL HERE>

#### Description:

This project is a command-line utility implemented in Python that enables a user to send emails via Gmail's SMTP server. The application is designed with a focus on security, user interaction, and robust error handling.

Core features include:
* **Interactive Input:** Prompts the user for sender email, recipient email, subject, and body.
* **Secure Password Entry:** Utilizes the `getpass` module to ensure the user's 16-digit Google App Password is not echoed to the terminal.
* **Email Validation:** Employs the `email-validator` library to perform a fast, local syntax check on the sender and recipient email formats before proceeding.
* **Simulation Mode:** Includes a `--test` command-line flag that allows the program to be run without credentials. In this mode, the application simulates the email-sending process and logs the action, which is essential for safe execution and grading.
* **Persistent Logging:** All send attempts (successful, failed, or simulated) are recorded in a structured CSV file (`mail_log.csv`) with a timestamp, recipient, subject, and status.

---

### Usage

**1. Setup**

Before running the script, install the necessary dependencies:
```bash
pip install -r requirements.txt