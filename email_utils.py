import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def enviar_emails(lista_emails, assunto, mensagem, email_origem, password):
    servidor = smtplib.SMTP("smtp.gmail.com", 587)
    servidor.starttls()
    servidor.login(email_origem, password)

    for email in lista_emails:
        msg = MIMEMultipart()
        msg["From"] = email_origem
        msg["To"] = email
        msg["Subject"] = assunto
        msg.attach(MIMEText(mensagem, "plain"))

        servidor.send_message(msg)

    servidor.quit()