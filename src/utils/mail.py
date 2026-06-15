from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType, NameEmail
from pydantic import BaseModel, EmailStr
from typing import List

class EmailSchema(BaseModel):
    email: List[NameEmail]


conf = ConnectionConfig(
    MAIL_USERNAME ="aadeshbudhathoki56@gmail.com",
    MAIL_PASSWORD = "qbht dhnk tonr etlb",
    MAIL_FROM = "aadeshbudhathoki56@gmail.com",
    MAIL_PORT = 465,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Aadesh Fast Api",
    MAIL_STARTTLS = False,
    MAIL_SSL_TLS = True,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)
async def send_mail(email: List[str]):
    html = """<p>Hi, Thanks for Registration. Our team will connect you soon ! <p>"""
    message = MessageSchema(
        subject="Registration Confirmation",
        recipients= email,  # Can include "Name <email@domain.com>" format
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"message": "email has been sent"}    