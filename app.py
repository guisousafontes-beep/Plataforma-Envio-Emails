import streamlit as st
from email_utils import enviar_emails
from excel_utils import ler_emails_excel

st.set_page_config(page_title="Envio de Emails", layout="centered")
st.title("📧 Plataforma de Envio de Emails")

ficheiro = st.file_uploader("Carregar ficheiro Excel", type=["xlsx"])

email_origem = st.text_input("Email Gmail de envio")
password = st.text_input("Password de aplicação Gmail", type="password")

assunto = st.text_input("Assunto do email")
mensagem = st.text_area("Mensagem do email", height=200)

if st.button("🚀 Enviar emails"):
    if not ficheiro or not assunto or not mensagem or not email_origem or not password:
        st.error("Preenche todos os campos e carrega o Excel.")
    else:
        lista_emails = ler_emails_excel(ficheiro)
        enviar_emails(
            lista_emails,
            assunto,
            mensagem,
            email_origem,
            password
        )
        st.success("Emails enviados com sucesso!")