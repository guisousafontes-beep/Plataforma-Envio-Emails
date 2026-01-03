import pandas as pd

def ler_emails_excel(ficheiro):
    df = pd.read_excel(ficheiro)
    return df["Email"].dropna().tolist()