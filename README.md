# GameStore API — Grupo 13

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-A30000?style=for-the-badge)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

## Sobre o projeto

A GameStore API é uma API REST desenvolvida para o Projeto Final de Back-End do Programa Trilhas, pelo Grupo 13. A aplicação gerencia o catálogo de uma loja de jogos, seus clientes, plataformas e pedidos.

A Entrega 1 implementou o gerenciamento de jogos, filtros, estoque, descontos e resumo do catálogo. A Entrega 2 ampliou a modelagem relacional em MySQL, com três novas entidades, endpoints, validações, integridade referencial e testes de integração.

## Integrantes — Grupo 13

| Integrante | GitHub | Responsabilidade |
|---|---|---|
| Samuel Carvalho de Maria | [Csamull](https://github.com/Csamull) | Liderança, configuração, integração, testes e documentação |
| Leandro Sousa Mendes | [leandrosousa29](https://github.com/leandrosousa29) | Modelagem de dados e Django Admin |
| João Batista Medeiros Conceição Filho | [joaobatistamedeiroscf](https://github.com/joaobatistamedeiroscf) | Serializers e validações |
| Gerson Martins Mendes | [gerson9990](https://github.com/gerson9990) | Desenvolvimento da API, CRUD, filtros e descontos |
| Yohanna Safira Feitoza Andrade Abreu | [hannaftz](https://github.com/hannaftz) | Testes e documentação — atribuição inicial |


Na segunda entrega, a implementação de ViewSets e relacionamentos inicialmente atribuída a Gerson foi assumida pelo líder do grupo em razão da indisponibilidade do integrante. As responsabilidades indicadas na tabela representam a organização das demandas; o histórico de commits e Pull Requests registra as contribuições efetivas.

## Tecnologias utilizadas

- Python 3.10 ou superior
- Django 5.2 e Django REST Framework
- MySQL 8.0 e Docker Compose
- python-dotenv
- Git e GitHub
- Django Admin
- Postman e APITestCase
- DBeaver

## Funcionalidades

- CRUD completo de jogos, plataformas, clientes e pedidos.
- Cadastro de jogos vinculados a plataformas por chave estrangeira.
- Pedidos vinculados a clientes e a um ou mais jogos.
- Controle do estoque cadastrado e dos preços dos jogos.
- Aplicação de descontos percentuais entre 1% e 90%.
- Resumo do catálogo, filtros por campos e relacionamentos, busca, ordenação e paginação.
- Validação de dados e proteção de registros relacionados.
- Painel administrativo e testes automatizados.

## Arquitetura

```mermaid
flowchart TD
    A[Cliente HTTP / Postman] --> B[URLs e DefaultRouter]
    B --> C[ViewSets]
    B --> R[Rota auxiliar de resumo]
    C --> D[Serializers]
    D --> M[Models Django]
    C --> M
    R --> M
    M --> DB[(MySQL 8.0)]
    ADMIN[Django Admin] --> M
```

O MySQL é executado em um container Docker com volume persistente. O Django utiliza seu ORM para acessar o banco e os serializers do DRF para validar os dados recebidos pela API.

### Estrutura do projeto

```text
trilhas-grupo13-gamestore/
├── config/
├── docker/
│   └── init/
│       └── 01-test-permissions.sql
├── jogos/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── test_entidades.py
├── docs/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── manage.py
├── requirements.txt
└── README.md
```

## Modelagem de dados

A aplicação possui quatro entidades e uma tabela intermediária gerada pelo Django.

```mermaid
erDiagram
    PLATAFORMA ||--o{ JOGO : possui
    CLIENTE ||--o{ PEDIDO : realiza
    JOGO ||--o{ PEDIDO_JOGOS : participa
    PEDIDO ||--o{ PEDIDO_JOGOS : contem
    PLATAFORMA {
        bigint id PK
        string nome UK
        string fabricante
        string tipo
        int ano_lancamento
    }
    JOGO {
        bigint id PK
        string titulo
        bigint plataforma_id FK
        string genero
        decimal preco
        int estoque
        date lancamento
    }
    CLIENTE {
        bigint id PK
        string nome
        string email UK
        string cpf UK
        string telefone
    }
    PEDIDO {
        bigint id PK
        datetime data_pedido
        string status
        string forma_pagamento
        decimal valor_total
        bigint cliente_id FK
    }
    PEDIDO_JOGOS {
        bigint id PK
        bigint pedido_id FK
        bigint jogo_id FK
    }
```

### Campos e regras

| Entidade | Campos próprios | Relacionamentos |
|---|---|---|
| Plataforma | nome, fabricante, tipo, ano_lancamento | Possui vários jogos |
| Jogo | titulo, genero, preco, estoque, lancamento | FK para Plataforma |
| Cliente | nome, email, cpf, telefone | Possui vários pedidos |
| Pedido | data_pedido, status, forma_pagamento, valor_total | FK para Cliente; N:N com Jogo |

- `Plataforma.tipo`: `console`, `pc`, `portatil`.
- `Pedido.status`: `aberto`, `pago`, `enviado`, `cancelado`.
- `Pedido.forma_pagamento`: `cartao`, `pix`, `boleto`.
- Valores monetários utilizam `DecimalField(10, 2)`.
- A data do pedido é preenchida automaticamente.
- O valor total do pedido é informado na requisição e deve ser positivo; esta versão não calcula automaticamente o total nem baixa o estoque.

### Tabelas MySQL

| Tabela | Chaves estrangeiras |
|---|---|
| jogos_plataforma | — |
| jogos_jogo | plataforma_id → jogos_plataforma.id |
| jogos_cliente | — |
| jogos_pedido | cliente_id → jogos_cliente.id |
| jogos_pedido_jogos | pedido_id → jogos_pedido.id; jogo_id → jogos_jogo.id |

Diagrama de modelagem: [PNG](docs/diagrama_er_gamestore.png) · [PDF](docs/diagrama_er_gamestore.pdf).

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

Crie um superusuário:

```bash
python manage.py createsuperuser
python manage.py runserver
```

Acesse http://127.0.0.1:8000/admin/ para gerenciar plataformas, jogos, clientes e pedidos.

## Endpoints da API

URL base: `http://127.0.0.1:8000/api/`.

As quatro entidades disponibilizam os seguintes endpoints:

| Recurso | Coleção | Detalhe |
|---|---|---|
| Jogos | /api/jogos/ | /api/jogos/{id}/ |
| Plataformas | /api/plataformas/ | /api/plataformas/{id}/ |
| Clientes | /api/clientes/ | /api/clientes/{id}/ |
| Pedidos | /api/pedidos/ | /api/pedidos/{id}/ |

| Método | Operação | Status de sucesso |
|---|---|---|
| GET | Listar ou consultar por ID | 200 |
| POST | Criar registro na coleção | 201 |
| PUT | Atualizar registro integralmente | 200 |
| PATCH | Atualizar parcialmente | 200 |
| DELETE | Excluir registro por ID | 204 |

### Rotas adicionais

| Método | Endpoint | Descrição |
|---|---|---|
| GET | /api/jogos/resumo/ | Total de jogos, estoque total e preço médio |
| POST | /api/jogos/{id}/aplicar_desconto/ | Aplicação de desconto percentual |

A rota de resumo foi implementada separadamente com `@api_view`.

## Exemplos de uso

Os exemplos consideram registros fictícios. Substitua os IDs pelos retornados nos cadastros realizados no seu banco.

### 1. Cadastrar plataforma

`POST /api/plataformas/`

```json
{
    "nome": "PS5",
    "fabricante": "Sony",
    "tipo": "console",
    "ano_lancamento": 2020
}
```

### 2. Cadastrar jogo

`POST /api/jogos/`

```json
{
    "titulo": "Jogo de exemplo",
    "plataforma": 1,
    "genero": "acao",
    "preco": "200.00",
    "estoque": 15,
    "lancamento": "2022-11-09"
}
```

O campo `plataforma` recebe o ID de uma plataforma existente, em vez das opções textuais utilizadas na primeira entrega.

### 3. Cadastrar cliente

`POST /api/clientes/`

```json
{
    "nome": "Cliente de teste",
    "email": "cliente@example.com",
    "cpf": "12345678901",
    "telefone": "98999999999"
}
```

### 4. Cadastrar pedido

`POST /api/pedidos/`

```json
{
    "cliente": 1,
    "jogos": [1],
    "status": "aberto",
    "forma_pagamento": "pix",
    "valor_total": "200.00"
}
```

### 5. Aplicar desconto

`POST /api/jogos/1/aplicar_desconto/`

```json
{
    "percentual": 20
}
```

Um jogo de R$ 200,00 passa a custar R$ 160,00. O cálculo usa Decimal, com arredondamento de duas casas decimais, e persiste o novo preço.

## Filtros, busca, ordenação e paginação

| Recurso | Exemplos de parâmetros |
|---|---|
| Jogos | `?plataforma=PS5`, `?plataforma_id=1`, `?genero=acao` |
| Plataformas | `?tipo=console`, `?fabricante=Sony` |
| Clientes | `?cpf=12345678901`, `?email=cliente@example.com` |
| Pedidos | `?cliente=1`, `?jogo=1`, `?status=aberto`, `?forma_pagamento=pix` |

Os filtros podem ser combinados. Também estão disponíveis busca e ordenação:

- Jogos: busca por título; ordenação por preço, título e lançamento.
- Plataformas: busca por nome e fabricante; ordenação por nome, fabricante e ano de lançamento.
- Clientes: busca por nome, e-mail e CPF; ordenação por nome e e-mail.
- Pedidos: busca por nome/e-mail do cliente e título do jogo; ordenação por data do pedido, valor total e status.

Exemplos:

```http
GET /api/jogos/?search=exemplo&ordering=-preco
GET /api/pedidos/?cliente=1&status=aberto
GET /api/jogos/resumo/?plataforma_id=1
GET /api/plataformas/?page=1&page_size=5
```

Por padrão, a paginação retorna 10 registros, com limite configurável de 100 por página.

## Validações e integridade

- Preço do jogo e valor total do pedido maiores que zero.
- Lançamento do jogo igual ou posterior a 01/01/1970.
- Estoque não negativo.
- CPF formado por 11 dígitos; e-mail e CPF únicos no banco. A validação não implementa o cálculo dos dígitos verificadores do CPF.
- Nome da plataforma único.
- IDs de plataforma, cliente e jogos devem corresponder a registros existentes.
- O pedido deve conter pelo menos um jogo no cadastro.
- Desconto inteiro entre 1 e 90, com preço resultante positivo.
- IDs e data automática do pedido são somente leitura.
- Exclusão de plataforma vinculada a jogos e de cliente vinculado a pedidos bloqueada por `PROTECT`.
- Na API, a exclusão de jogos vinculados a pedidos é bloqueada para preservar o histórico.

### Status HTTP

| Código | Significado |
|---|---|
| 200 | Operação bem-sucedida |
| 201 | Registro criado |
| 204 | Exclusão sem conteúdo na resposta |
| 400 | Dados inválidos ou referência incorreta |
| 404 | Registro não encontrado |
| 405 | Método não permitido |
| 409 | Conflito por relacionamento existente |

## Testes e qualidade

### Testes automatizados (APITestCase)

```bash
python manage.py test jogos --verbosity 2
```

Os testes usam um banco temporário, separado do banco de desenvolvimento.

| Conjunto | Quantidade | Aprovados |
|---|---:|---:|
| Primeira entrega — jogos | 33 | 33 |
| Segunda entrega — novas entidades e integridade | 15 | 15 |
| **Total** | **48** | **48** |

Resultado da validação local após o merge da GAME-04: 48 testes aprovados, nenhuma falha, em 1,709 s.

### Testes no Postman — Entrega 2

[Importar coleção da segunda entrega](docs/postman_collection_entrega2.json).

Com o servidor Django ativo, importe a coleção, selecione todas as pastas e execute uma iteração na ordem original em um banco local de desenvolvimento. A coleção utiliza variáveis para armazenar os IDs dos dados fictícios criados e realiza a limpeza dos registros de teste ao final.

| Categoria | Requisições |
|---|---:|
| Plataformas | 6 |
| Clientes | 8 |
| Jogos e regras de negócio | 15 |
| Pedidos e relacionamentos | 12 |
| Integridade e limpeza | 9 |
| **Total** | **50** |

Execução registrada em 19/12/2026:

- 78 verificações aprovadas de 78 executadas (100%).
- 0 falhas, 0 verificações ignoradas e 0 erros.
- Tempo registrado: 6,308 s.

![Resultado da coleção da Entrega 2](docs/resultado_testes_postman_entrega2.png)

A [coleção da Entrega 1](docs/postman_collection.json) e sua [evidência histórica](docs/resultado_testes_postman.png) foram preservadas. Alguns exemplos da coleção antiga utilizam o formato anterior do campo plataforma e não representam a API atual.

### Evidências de modelagem no DBeaver

A conexão ao MySQL foi validada no DBeaver. A consulta ao catálogo `information_schema.KEY_COLUMN_USAGE` retornou quatro relacionamentos nas tabelas da aplicação.

```sql
SELECT
    TABLE_NAME AS tabela,
    COLUMN_NAME AS chave_estrangeira,
    REFERENCED_TABLE_NAME AS tabela_referenciada,
    REFERENCED_COLUMN_NAME AS coluna_referenciada
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = DATABASE()
  AND TABLE_NAME LIKE 'jogos_%'
  AND REFERENCED_TABLE_NAME IS NOT NULL;
```

![Tabelas da aplicação no DBeaver](docs/dbeaver_tabelas_entrega2.png)

![Chaves estrangeiras no DBeaver](docs/dbeaver_relacionamentos_entrega2.png)

## Organização do desenvolvimento

| Demanda | Descrição |
|---|---|
| GAME-01 | Configuração, liderança e integração |
| GAME-02 | Modelagem e Django Admin |
| GAME-03 | Serializers e validações |
| GAME-04 | CRUD, filtros, regras de negócio e tratamento de conflitos |
| GAME-05 | Testes, documentação e evidências |

A integração é organizada por branches, Pull Requests e revisões de código. A entrega é acadêmica e destinada à execução local; a API não deve ser exposta em produção sem autenticação, autorização e configuração de segurança adequadas. Os testes utilizam dados fictícios.

---

**Programa Trilhas | Projeto Final Back-End | Grupo 13 — 2026**

