# utils/parser.py

import re

def extract_email(text):

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return email[0] if email else "Not Found"


def extract_phone(text):

    phone = re.findall(
        r"\+?\d[\d\s\-]{8,15}",
        text
    )

    return phone[0] if phone else "Not Found"


def extract_name(text):

    lines = text.split("\n")

    for line in lines:
        if len(line.split()) <= 4:
            return line.strip()

    return "Not Found"