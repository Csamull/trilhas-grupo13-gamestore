
# GameStore API — Grupo 13

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-A30000?style=for-the-badge)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

## Sobre o projeto

A GameStore API é uma API REST desenvolvida para o
Projeto Final de Back-End do Programa Trilhas.

A aplicação tem como objetivo gerenciar o catálogo
de uma loja de jogos físicos e digitais, permitindo
o cadastro, consulta, atualização e exclusão de jogos,
além do gerenciamento de preços, estoque e descontos.


## Integrantes — Grupo 13

| Integrante | GitHub | Responsabilidade |
|---|---|---|
| Samuel Carvalho de Maria | [Csamull](https://github.com/Csamull) | Liderança, configuração, integração, testes e documentação |
| Leandro Sousa Mendes | [leandrosousa29](https://github.com/leandrosousa29) | Modelagem de dados e Django Admin |
| João Batista Medeiros Conceição Filho | [joaobatistamedeiroscf](https://github.com/joaobatistamedeiroscf) | Serializers e validações |
| Gerson Martins Mendes | [gerson9990](https://github.com/gerson9990) | Desenvolvimento da API, CRUD, filtros e descontos |
| Yohanna Safira Feitoza Andrade Abreu | [hannaftz](https://github.com/hannaftz) | Testes e documentação — atribuição inicial |


## Tecnologias utilizadas

- Python
- Django 5.2
- Django REST Framework
- MySQL 8.0
- Docker Compose
- python-dotenv
- Git e GitHub
- Django Admin
- Postman
- APITestCase

## Funcionalidades

- CRUD completo de jogos.
- Cadastro de jogos para diferentes plataformas.
- Controle de estoque.
- Validação de preços e datas de lançamento.
- Filtros por plataforma e gênero.
- Aplicação de descontos entre 1% e 90%.
- Resumo do catálogo.
- Busca por título.
- Ordenação dos resultados.
- Paginação.
- Painel administrativo.
- Testes automatizados.

## Arquitetura do projeto

A aplicação utiliza a arquitetura do Django em conjunto
com os recursos disponibilizados pelo Django REST Framework.

O fluxo de processamento das requisições ocorre da seguinte
forma:

```mermaid
flowchart TD
    A[Cliente HTTP / Postman] --> B[URLs e Router]
    B --> C[JogoViewSet]
    B --> H[Rota auxiliar de resumo]
    C --> D[JogoSerializer]
    C --> E[DescontoSerializer]
    D --> F[Model Jogo]
    E --> C
    C --> F
    H --> F
    F --> G[(MySQL 8.0)]
```

### Estrutura de diretórios

```text
trilhas-grupo13-gamestore/
├── config/
├── docker/
│   └── init/
│       └── 01-test-permissions.sql
├── jogos/
├── docs/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── manage.py
├── requirements.txt
└── README.md
```

## Modelagem de dados

A entidade principal da aplicação é o model Jogo.

| Campo | Tipo | Descrição |
|---|---|---|
| id | BigAutoField | Identificador único |
| titulo | CharField | Título do jogo |
| plataforma | CharField | Plataforma do jogo |
| genero | CharField | Gênero do jogo |
| preco | DecimalField | Preço de venda |
| estoque | PositiveIntegerField | Quantidade disponível |
| lancamento | DateField | Data de lançamento |

### Plataformas disponíveis

| Valor | Plataforma |
|---|---|
| pc | PC |
| ps5 | PlayStation 5 |
| xbox | Xbox |
| switch | Nintendo Switch |


## Instalação e execução

### 1. Pré-requisitos

Antes de iniciar, é necessário ter instalado:

- Python 3.10 ou superior.
- Git.
- Docker Desktop com Docker Compose.
- Pip (gerenciador de pacotes do Python).

O Docker Desktop deve estar em execução antes de iniciar o banco de dados.

### 2. Clonar o repositório

```bash
git clone https://github.com/Csamull/trilhas-grupo13-gamestore.git
cd trilhas-grupo13-gamestore
```

### 3. Configurar as variáveis de ambiente

Crie o arquivo `.env` a partir do modelo disponibilizado:

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux ou macOS:

```bash
cp .env.example .env
```

Abra o arquivo `.env` e configure as variáveis necessárias.

É importante que as credenciais do MySQL e do Django sejam compatíveis:

| Variável | Descrição |
|---|---|
| MYSQL_ROOT_PASSWORD | Senha do usuário root do MySQL |
| MYSQL_DATABASE | Nome do banco de dados |
| MYSQL_USER | Usuário do banco |
| MYSQL_PASSWORD | Senha do usuário do banco |
| MYSQL_PORT | Porta local do MySQL |
| DB_NAME | Nome do banco utilizado pelo Django |
| DB_USER | Usuário utilizado pelo Django |
| DB_PASSWORD | Senha utilizada pelo Django |
| DB_HOST | Endereço do banco de dados |
| DB_PORT | Porta utilizada pelo Django |
| DJANGO_SECRET_KEY | Chave secreta do Django |
| DJANGO_DEBUG | Ativa ou desativa o modo de depuração |

**Importante:** `MYSQL_DATABASE` e `DB_NAME`, `MYSQL_USER` e `DB_USER`, assim como as respectivas senhas, devem corresponder. O `DB_HOST` deve permanecer como `127.0.0.1` quando o Django estiver sendo executado fora do Docker. `DB_PORT` deve corresponder à porta definida em `MYSQL_PORT`.

### 4. Inicializar o MySQL com Docker Compose

Com o Docker Desktop em execução, inicialize o banco de dados:

```bash
docker compose up -d
```

Verifique o estado do container:

```bash
docker compose ps
```

Aguarde até que o serviço MySQL apresente o estado `healthy`, indicando que o banco está disponível.

Caso necessário, consulte os registros de inicialização:

```bash
docker compose logs -f db
```

### 5. Criar o ambiente virtual

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 6. Instalar as dependências

Atualize o gerenciador de pacotes e instale as dependências do projeto:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 7. Aplicar as migrations

Com o MySQL em execução, aplique as migrations do Django:

```bash
python manage.py migrate
```

### 8. Verificar a configuração

Execute a verificação do Django:

```bash
python manage.py check
```

Se nenhuma inconsistência for identificada, o ambiente estará configurado corretamente.

### 9. Executar o servidor

Inicie a aplicação:

```bash
python manage.py runserver
```

A API estará disponível em:

http://127.0.0.1:8000/api/jogos/

### 10. Encerrar o ambiente

Para interromper os containers do Docker:

```bash
docker compose down
```

Os dados do MySQL permanecem armazenados no volume persistente, mesmo após a interrupção dos containers.

## Painel administrativo

Para utilizar o Django Admin, crie um superusuário:

```bash
python manage.py createsuperuser
```

Informe o usuário, e-mail e senha solicitados.

Inicie o servidor e acesse:

http://127.0.0.1:8000/admin/

O painel permite cadastrar, consultar, editar e excluir jogos,
além de pesquisar registros e aplicar filtros por plataforma
e gênero.

## Endpoints da API

URL base:

```text
http://127.0.0.1:8000/api/
```

| Método | Endpoint | Descrição | Status |
|---|---|---|---|
| GET | /api/jogos/ | Listar jogos | 200 |
| POST | /api/jogos/ | Cadastrar jogo | 201 |
| GET | /api/jogos/{id}/ | Consultar jogo | 200 |
| PUT | /api/jogos/{id}/ | Atualizar completamente | 200 |
| PATCH | /api/jogos/{id}/ | Atualizar parcialmente | 200 |
| DELETE | /api/jogos/{id}/ | Excluir jogo | 204 |
| GET | /api/jogos/resumo/ | Resumo do catálogo | 200 |
| POST | /api/jogos/{id}/aplicar_desconto/ | Aplicar desconto | 200 |

## Exemplos de utilização

Os IDs e valores apresentados são exemplos.

### POST — Cadastrar um jogo

Endpoint:

```http
POST /api/jogos/
```

Corpo da requisição:

```json
{
    "titulo": "God of War Ragnarok",
    "plataforma": "ps5",
    "genero": "acao",
    "preco": "299.90",
    "estoque": 15,
    "lancamento": "2022-11-09"
}
```

Resposta — HTTP 201 Created:

```json
{
    "id": 1,
    "titulo": "God of War Ragnarok",
    "plataforma": "ps5",
    "genero": "acao",
    "preco": "299.90",
    "estoque": 15,
    "lancamento": "2022-11-09"
}
```

### GET — Listar jogos

```http
GET /api/jogos/
```

Resposta — HTTP 200 OK:

```json
{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "titulo": "God of War Ragnarok",
            "plataforma": "ps5",
            "genero": "acao",
            "preco": "299.90",
            "estoque": 15,
            "lancamento": "2022-11-09"
        }
    ]
}
```

### GET — Consultar um jogo

```http
GET /api/jogos/1/
```

Resposta — HTTP 200 OK:

```json
{
    "id": 1,
    "titulo": "God of War Ragnarok",
    "plataforma": "ps5",
    "genero": "acao",
    "preco": "299.90",
    "estoque": 15,
    "lancamento": "2022-11-09"
}
```

### PUT — Atualização completa

```http
PUT /api/jogos/1/
```

Corpo:

```json
{
    "titulo": "God of War Ragnarok",
    "plataforma": "ps5",
    "genero": "acao",
    "preco": "249.90",
    "estoque": 20,
    "lancamento": "2022-11-09"
}
```

Resposta — HTTP 200 OK:

```json
{
    "id": 1,
    "titulo": "God of War Ragnarok",
    "plataforma": "ps5",
    "genero": "acao",
    "preco": "249.90",
    "estoque": 20,
    "lancamento": "2022-11-09"
}
```

### PATCH — Atualização parcial

```http
PATCH /api/jogos/1/
```

Corpo:

```json
{
    "estoque": 30
}
```

Resposta — HTTP 200 OK:

```json
{
    "id": 1,
    "titulo": "God of War Ragnarok",
    "plataforma": "ps5",
    "genero": "acao",
    "preco": "249.90",
    "estoque": 30,
    "lancamento": "2022-11-09"
}
```

### DELETE — Excluir jogo

```http
DELETE /api/jogos/1/
```

Resposta:

```text
204 No Content
```

A operação não retorna conteúdo no corpo da resposta.

## Filtros

### Filtrar por plataforma

```http
GET /api/jogos/?plataforma=ps5
```

### Filtrar por gênero

```http
GET /api/jogos/?genero=acao
```

### Combinar filtros

```http
GET /api/jogos/?plataforma=ps5&genero=acao
```

## Regra de negócio — Aplicação de desconto

A API permite aplicar descontos percentuais inteiros
entre 1% e 90%, inclusive.

O novo preço é calculado utilizando Decimal e
arredondado para duas casas decimais.

O preço atualizado é persistido no banco de dados
e deve permanecer maior que zero.

```http
POST /api/jogos/1/aplicar_desconto/
```

Corpo:

```json
{
    "percentual": 20
}
```

Considerando um preço anterior de R$ 299,90,
o preço atualizado será R$ 239,92.

Resposta — HTTP 200 OK:

```json
{
    "id": 1,
    "titulo": "God of War Ragnarok",
    "percentual_desconto": "20",
    "preco_atualizado": "239.92"
}
```

### Desconto inválido

```json
{
    "percentual": 95
}
```

Resposta — HTTP 400 Bad Request.

O preço do jogo permanece inalterado.

## Rota auxiliar — Resumo do catálogo

A rota auxiliar foi implementada utilizando
o decorator `@api_view`, independentemente do
ModelViewSet.

```http
GET /api/jogos/resumo/
```

Exemplo de resposta:

```json
{
    "total_jogos": 2,
    "preco_medio": 150.0,
    "estoque_total": 50
}
```

A rota também aceita filtros por plataforma e gênero.

## Validações

- O preço deve ser maior que zero.
- A data de lançamento deve ser igual ou posterior
  a 01/01/1970.
- O estoque não pode ser negativo.
- A plataforma deve corresponder às opções permitidas.
- O desconto deve ser um número inteiro entre 1 e 90.
- O preço final após o desconto deve ser maior que zero.
- O identificador do jogo é somente leitura.

### Exemplo de preço inválido

Requisição com preço igual a zero:

```json
{
    "titulo": "Jogo Teste",
    "plataforma": "pc",
    "genero": "aventura",
    "preco": "0",
    "estoque": 10,
    "lancamento": "2024-01-01"
}
```

Resposta — HTTP 400 Bad Request:

```json
{
    "preco": [
        "O preço do jogo deve ser maior que zero."
    ]
}
```

## Status HTTP

| Código | Significado |
|---|---|
| 200 | Operação realizada com sucesso |
| 201 | Registro criado |
| 204 | Registro excluído sem conteúdo de resposta |
| 400 | Dados inválidos |
| 404 | Recurso não encontrado |
| 405 | Método HTTP não permitido |

## Funcionalidades extras

### Busca por título

```http
GET /api/jogos/?search=god
```

### Ordenação crescente por preço

```http
GET /api/jogos/?ordering=preco
```

### Ordenação decrescente por preço

```http
GET /api/jogos/?ordering=-preco
```

Também é possível ordenar por título e lançamento.

### Paginação

A API retorna 10 registros por página por padrão,
permitindo configurar até 100 registros por página.

```http
GET /api/jogos/?page=2
```

```http
GET /api/jogos/?page_size=5
```

## Testes automatizados

Os testes foram implementados utilizando APITestCase,
do Django REST Framework.

Para executar:

```bash
python manage.py test jogos --verbosity 2
```

### Cobertura dos cenários

| Categoria | Quantidade de testes |
|---|---:|
| CRUD | 6 |
| Validações | 8 |
| Erros HTTP | 2 |
| Filtros | 3 |
| Descontos | 6 |
| Rota auxiliar | 3 |
| Funcionalidades extras | 5 |
| Total | 33 |

Os testes utilizam um banco de dados temporário,
preservando os registros do ambiente de desenvolvimento.

## Coleção de requisições

A coleção de requisições do Postman está disponível em:

[Baixar coleção Postman](docs/postman_collection.json)

### Resultado da validação no Postman

- 40 requisições executadas.
- 72 verificações realizadas.
- 72 verificações aprovadas.
- 0 falhas.
- 100% de aproveitamento.

![Resultado dos testes no Postman](docs/resultado_testes_postman.png)

Para utilizá-la:

1. Abra o Postman.
2. Clique em Import.
3. Selecione o arquivo da coleção.
4. Execute o servidor Django.
5. Realize as requisições disponíveis.

## Organização do desenvolvimento

O desenvolvimento foi organizado utilizando GitHub Issues,
GitHub Projects, branches e Pull Requests.

| Demanda | Descrição |
|---|---|
| GAME-01 | Configuração, liderança e integração |
| GAME-02 | Modelagem e Django Admin |
| GAME-03 | Serializers e validações |
| GAME-04 | CRUD, filtros e descontos |
| GAME-05 | Testes, qualidade e documentação |

As contribuições foram integradas à branch main por
meio de Pull Requests, preservando o histórico individual
dos commits.

## Considerações finais

A GameStore API aplica os principais conceitos de
desenvolvimento Back-End, incluindo modelagem de dados,
persistência, arquitetura REST, validações, regras de negócio,
versionamento colaborativo e testes automatizados.

O projeto foi desenvolvido para fins acadêmicos
no Programa Trilhas.

---

**Programa Trilhas | Projeto Final Back-End | Grupo 13 — 2026**
