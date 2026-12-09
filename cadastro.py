import conexaoBanco

ALUNOS = [
    ("Ana Beatriz Oliveira", "a0000001", "(43) 99123-4501", "Rua Sergipe, 420 - Centro, Londrina - PR"),
    ("Bruno Henrique Santos", "a0000002", "(43) 99876-5402", "Av. Higienópolis, 1150 - Centro, Londrina - PR"),
    ("Camila Fernanda Costa", "a0000003", "(43) 98412-3303", "Rua Pará, 890 - Centro, Londrina - PR"),
    ("Daniel Eduardo Almeida", "a0000004", "(43) 99654-7804", "Av. Maringá, 1840 - Vitória, Londrina - PR"),
    ("Eduarda Cristina Lima", "a0000005", "(43) 99102-8805", "Rua Pio XII, 315 - Centro, Londrina - PR"),
    ("Felipe Augusto Rocha", "a0000006", "(43) 98845-1206", "Av. Tiradentes, 950 - Shangri-lá, Londrina - PR"),
    ("Gabriela Martins Souza", "a0000007", "(43) 99931-6707", "Rua Goiás, 1420 - Centro, Londrina - PR"),
    ("Henrique Barbosa Pereira", "a0000008", "(43) 99214-0908", "Av. Bandeirantes, 610 - Vila Ipiranga, Londrina - PR"),
    ("Isabela Mendes Carvalho", "a0000009", "(43) 98477-5509", "Rua Pernambuco, 730 - Centro, Londrina - PR"),
    ("João Pedro Ribeiro", "a0000010", "(43) 99789-2110", "Av. Duque de Caxias, 2100 - Jardim Londrilar, Londrina - PR"),
]


def criar_banco(alunos=ALUNOS):
    """
        Responsável por:
        ● Estabelecer uma conexão com o PostgreSQL.
        ● Criar a tabela alunos.
        ● Inserir registros na tabela.
        ● Exibir uma mensagem confirmando a inserção dos dados.
        ● Encerrar a conexão com o banco.
    """

    conec = conexaoBanco.conexaoBanco()

    if conec is None:
        print("Não foi possível estabelecer a conexão com o banco de dados.")
        return False

    cursor = None

    try:
        cursor = conec.cursor()

        comando_criacao = """
            CREATE TABLE IF NOT EXISTS alunos (
                id SERIAL PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                ra VARCHAR(15) UNIQUE NOT NULL,
                telefone VARCHAR(20),
                endereco VARCHAR(200)
            );
        """
        cursor.execute(comando_criacao)

        comando_insercao = """
            INSERT INTO alunos (nome, ra, telefone, endereco)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (ra) DO NOTHING;
        """
        cursor.executemany(comando_insercao, alunos)

        conec.commit()
        print("Tabela 'alunos' verificada/criada e dados inseridos com sucesso.")
        return True

    except Exception as erro:
        if conec is not None:
            conec.rollback()
        print(f"Erro ao criar tabela ou inserir dados: {erro}")
        return False

    finally:
        if cursor is not None:
            cursor.close()
        if conec is not None and not conec.closed:
            conec.close()
            print("Conexão com o banco encerrada.")


if __name__ == "__main__":
    criar_banco()