import csv
from google import genai
from getpass import getpass
import time

# Solicita API key
api_key = getpass("Enter your Gemini API key: ")
client = genai.Client(api_key=api_key)

# Ler dados do CSV
pessoas = []

with open("dados.csv") as arquivo:
    leitor = csv.reader(arquivo)
    next(leitor)

    for linha in leitor:
        nome = linha[0]
        idade = linha[1]
        pessoas.append(f"{nome} ({idade})")

# Monta lista para IA
lista_pessoas = "\n".join(pessoas)

prompt = f"""
Classify each person as:
child, adult or elderly.

Format:
Name - Classification

List:
{lista_pessoas}
"""

# Tentar até 3 vezes (evita erro de limite)
for tentativa in range(3):
    try:
        resposta = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        print(resposta.text)
        break

    except Exception as e:
        print("Retrying...", e)
        time.sleep(45)