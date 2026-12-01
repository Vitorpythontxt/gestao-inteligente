
import os
import psycopg2
from dotenv import load_dotenv
from getpass import getpass

load_dotenv(override=True)

def conectar_banco():
    try:
        senha = os.getenv("DB_PASSWORD")

        if not senha:
            senha = getpass("Digite sua senha do PostgreSQL: ")

        conexao = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=senha,
            port=os.getenv("DB_PORT")
        )

        print("Conexão com PostgreSQL realizada!")
        return conexao

    except Exception as erro:
        print("Erro na conexão:", repr(erro))
        return None
