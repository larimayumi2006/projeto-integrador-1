import conexaoBanco


def exibir_alunos(registros):
    """Formata e apresenta os registros de alunos no terminal."""
    if not registros:
        print("Nenhum registro encontrado.")
        return

    for aluno in registros:
        id_aluno, nome, ra, telefone, endereco = aluno
        print(
            f"ID: {id_aluno} | RA: {ra} | Nome: {nome} | "
            f"Telefone: {telefone} | Endereço: {endereco}"
        )


def consultar_dados():
    """
    Responsável por:
    - Estabelecer uma conexão com o PostgreSQL.
    - Consultar todos os alunos cadastrados.
    - Apresentar os resultados no terminal.
    - Encerrar a conexão com o banco.
    """
    conec = conexaoBanco.conexaoBanco()

    if conec is None:
        return None

    cursor = None

    try:
        cursor = conec.cursor()
        cursor.execute("SELECT id, nome, ra, telefone, endereco FROM alunos ORDER BY id;")
        resultados = cursor.fetchall()

        print("\n--- Todos os alunos cadastrados ---")
        exibir_alunos(resultados)
        return resultados

    except Exception as erro:
        print(f"Erro ao consultar todos os alunos: {erro}")
        return None

    finally:
        if cursor is not None:
            cursor.close()
        if conec is not None and not conec.closed:
            conec.close()
            print("Conexão com o banco encerrada.")


def consultar_aluno_por_ra(ra):
    """
    Responsável por:
    - Estabelecer uma conexão com o PostgreSQL.
    - Consultar um aluno específico pelo RA.
    - Apresentar os resultados no terminal.
    - Encerrar a conexão com o banco.
    """
    conec = conexaoBanco.conexaoBanco()

    if conec is None:
        return None

    cursor = None

    try:
        cursor = conec.cursor()
        cursor.execute(
            "SELECT id, nome, ra, telefone, endereco FROM alunos WHERE ra = %s;",
            (ra,),
        )
        resultados = cursor.fetchall()

        print(f"\n--- Resultado da consulta para RA '{ra}' ---")
        exibir_alunos(resultados)
        return resultados

    except Exception as erro:
        print(f"Erro ao consultar aluno por RA: {erro}")
        return None

    finally:
        if cursor is not None:
            cursor.close()
        if conec is not None and not conec.closed:
            conec.close()
            print("Conexão com o banco encerrada.")


if __name__ == "__main__":
    consultar_dados()
    ra_busca = input("\nDigite o RA do aluno que deseja consultar: ").strip()
    consultar_aluno_por_ra(ra_busca)