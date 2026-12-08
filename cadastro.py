import conexaoBanco

alunos = """USE escola;
            INSERT INTO alunos (nome, ra, telefone, endereco) VALUES
            ('Ana Beatriz Oliveira', 'a0000001', '(43) 99123-4501', 'Rua Sergipe, 420 - Centro, Londrina - PR'),
            ('Bruno Henrique Santos', 'a0000002', '(43) 99876-5402', 'Av. Higienópolis, 1150 - Centro, Londrina - PR'),
            ('Camila Fernanda Costa', 'a0000003', '(43) 98412-3303', 'Rua Pará, 890 - Centro, Londrina - PR'),
            ('Daniel Eduardo Almeida', 'a0000004', '(43) 99654-7804', 'Av. Maringá, 1840 - Vitória, Londrina - PR'),
            ('Eduarda Cristina Lima', 'a0000005', '(43) 99102-8805', 'Rua Pio XII, 315 - Centro, Londrina - PR'),
            ('Felipe Augusto Rocha', 'a0000006', '(43) 98845-1206', 'Av. Tiradentes, 950 - Shangri-lá, Londrina - PR'),
            ('Gabriela Martins Souza', 'a0000007', '(43) 99931-6707', 'Rua Goiás, 1420 - Centro, Londrina - PR'),
            ('Henrique Barbosa Pereira', 'a0000008', '(43) 99214-0908', 'Av. Bandeirantes, 610 - Vila Ipiranga, Londrina - PR'),
            ('Isabela Mendes Carvalho', 'a0000009', '(43) 98477-5509', 'Rua Pernambuco, 730 - Centro, Londrina - PR'),
            ('João Pedro Ribeiro', 'a0000010', '(43) 99789-2110', 'Av. Duque de Caxias, 2100 - Jardim Londrilar, Londrina - PR'); """

def criar_banco(alunos=alunos):
    """
    Responsável por:
    ● Criar a tabela alunos.
    ● Inserir registros na tabela.
    ● Exibir uma mensagem confirmando a inserção dos dados.
    ● Encerrar a conexão com o banco.
    """

    conec = conexaoBanco.conexaoBanco()

    if conec is None:
        print("Não foi possível estabelecer a conexão com o banco de dados.")
        return None

    cursor = None

    try:
        cursor = conec.cursor()

        comando = """ 
            CREATE DATABASE IF NOT EXISTS escola

            USE escola;

            CREATE TABLE IF NOT EXISTS alunos (
                id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                ra VARCHAR(15) UNIQUE NOT NULL,
                telefone VARCHAR(20),
                endereco VARCHAR(200)
            );
            """ 

        cursor.execute(comando)

        cursor.execute(alunos)

        print("Banco de dados e tabela criados com sucesso.")
        return True
    
    except Exception as erro:
        print(f"Erro ao executar SELECT: {erro}")
        return None

    finally:
        # Fecha o cursor mesmo se ocorrer um erro.
        if cursor is not None:
            cursor.close()
        if conec is not None and conec.is_connected():
            conec.close()

#Executando
criar_banco()