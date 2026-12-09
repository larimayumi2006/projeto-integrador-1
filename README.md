Integração entre Python, PostgreSQL e Docker com dois serviços (`db` e `python`).

## Estrutura do projeto

- `compose.yaml`: configura os serviços `db` e `python`, volume persistente e rede interna.
- `Dockerfile`: cria a imagem Python com as dependências do `requirements.txt`.
- `requirements.txt`: lista a biblioteca `psycopg2-binary`.
- `conexaoBanco.py`: gere a ligação ao PostgreSQL.
- `cadastro.py`: cria a tabela `alunos` e insere registos fictícios.
- `consulta.py`: consulta todos os alunos e pesquisa um aluno pelo RA, imprimindo no terminal.

## Como executar
primeiramente tem que estar no caminho da pasta onde está o projeto, depois escrever a seguinte sequencia no terminal:

* docker compose version
* docker compose up -d db
* docker compose run --rm python python cadastro.py
* docker compose run --rm python python consulta.py

para remover os containers
* docker compose down

para apagar também os dados do banco
* docker compose down -v