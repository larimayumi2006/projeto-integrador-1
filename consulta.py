import conexaoBanco



def consultar_dados():
    """
    Responsável por:
    ● Consultar todos os alunos cadastrados.
    ● Apresentar os resultados no terminal.
    ● Encerrar a conexão com o banco.
    """
    conec = conexaoBanco.conexaoBanco()

    if conec is None:
        return None

    cursor = None

    try:
        cursor = conec.cursor()

        comando = """ 
            USE escola;
            SELECT * FROM alunos;
            """

        cursor.execute(comando)

        # Retorna os registros encontrados.
        return cursor.fetchall()

    except Exception as erro:
            print(f"Erro ao executar SELECT: {erro}")
            return None
    
    finally:
        # Fecha o cursor mesmo se ocorrer um erro.
        if cursor is not None:
            cursor.close()
        if conec is not None and conec.is_connected():
            conec.close()


def consultar_aluno_por_ra(ra):
    """
    Responsável por:
    ● Consultar um aluno específico pelo RA.
    ● Apresentar os resultados no terminal.
    ● Encerrar a conexão com o banco.
    """
    conec = conexaoBanco.conexaoBanco()

    if conec is None:
        return None

    cursor = None

    try:
        cursor = conec.cursor()

        comando = f""" 
            USE escola;
            SELECT * FROM alunos WHERE ra = '{ra}';
            """

        cursor.execute(comando)

        # Retorna os registros encontrados.
        return cursor.fetchall()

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
consultar_dados()

ra = input("Digite o RA do aluno que deseja consultar: ")
consultar_aluno_por_ra(ra)