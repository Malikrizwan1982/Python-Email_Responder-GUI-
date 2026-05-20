import imaplib
import email
from email.header import decode_header
from datetime import datetime
from app.config import EMAIL, PASSWORD


def _get_body(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                return part.get_payload(decode=True).decode(errors="ignore")
    return msg.get_payload(decode=True).decode(errors="ignore")


class EmailClient:

    def __init__(self):
        self.mail = None

    def connect(self):
        self.mail = imaplib.IMAP4_SSL("imap.gmail.com")
        self.mail.login(EMAIL, PASSWORD)
        self.mail.select("inbox")

    def fetch_today(self):
        today = datetime.now().strftime("%d-%b-%Y")
        return self._fetch(f'SINCE "{today}"')

    def fetch_by_date(self, date_str):
        formatted = datetime.strptime(date_str, "%Y-%m-%d").strftime("%d-%b-%Y")
        return self._fetch(f'SINCE "{formatted}"')

    def _fetch(self, query):
        self.connect()

        status, data = self.mail.search(None, query)
        emails = []

        for num in data[0].split()[::-1]:
            _, msg_data = self.mail.fetch(num, "(RFC822)")

            for part in msg_data:
                if isinstance(part, tuple):
                    msg = email.message_from_bytes(part[1])

                    subject, enc = decode_header(msg["Subject"])[0]
                    if isinstance(subject, bytes):
                        subject = subject.decode(enc or "utf-8", errors="ignore")

                    emails.append({
                        "from": msg.get("From"),
                        "subject": subject,
                        "body": _get_body(msg)
                    })

        self.mail.logout()
        return emails