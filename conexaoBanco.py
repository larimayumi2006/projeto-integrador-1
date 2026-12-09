import os
import psycopg2 #pip install psycopg2-binary
from psycopg2 import Error


def conexaoBanco():
    """
    Estabelece uma conexão com o banco de dados PostgreSQL.
    Retorna a conexão se bem-sucedida, caso contrário, retorna None.
    """
    try:
        conexao = psycopg2.connect(
            host=os.getenv("DB_HOST", "db"),
            port=os.getenv("DB_PORT", "5432"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "postgres"),
            dbname=os.getenv("DB_NAME", "escola"),
        )
        print("Conexão com o PostgreSQL estabelecida.")
        return conexao

    except Error as erro:
        print(f"Erro ao conectar ao PostgreSQL: {erro}")
        return None