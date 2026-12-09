Integração entre Python, PostgreSQL e Docker com dois serviços (`db` e `python`).

## Estrutura do projeto

- `compose.yaml`: configura os serviços `db` e `python`, volume persistente e rede interna.
- `Dockerfile`: cria a imagem Python com as dependências do `requirements.txt`.
- `requirements.txt`: lista a biblioteca `psycopg2-binary`.
- `conexaoBanco.py`: gere a ligação ao PostgreSQL.
- `cadastro.py`: cria a tabela `alunos` e insere registos fictícios.
- `consulta.py`: consulta todos os alunos e pesquisa um aluno pelo RA, imprimindo no terminal.

## Como executar

1. Subir o serviço de base de dados:
   ```bash
   docker compose up -d db