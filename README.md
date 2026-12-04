
# GameStore API — Grupo 13

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-A30000?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

## Sobre o projeto

A GameStore API é uma API REST desenvolvida para o
Projeto Final de Back-End do Programa Trilhas.

A aplicação tem como objetivo gerenciar o catálogo
de uma loja de jogos físicos e digitais, permitindo
o cadastro, consulta, atualização e exclusão de jogos,
além do gerenciamento de preços, estoque e descontos.

## Integrantes — Grupo 13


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
- SQLite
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
    F --> G[(SQLite)]
```

### Estrutura de diretórios

```text
trilhas-grupo13-gamestore/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── jogos/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── docs/
│   └── postman_collection.json
├── .gitignore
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

- Python 3.10 ou superior, compatível com as dependências.
- Git.
- Pip.

O ambiente utilizado no desenvolvimento foi o Python 3.14.

### 2. Clonar o repositório

```bash
git clone https://github.com/Csamull/trilhas-grupo13-gamestore.git
cd trilhas-grupo13-gamestore
```

### 3. Criar o ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source venv/bin/activate
```

### 5. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 6. Aplicar as migrations

```bash
python manage.py migrate
```

### 7. Verificar as configurações

```bash
python manage.py check
```

### 8. Executar o servidor

```bash
python manage.py runserver
```

A API estará disponível em:

http://127.0.0.1:8000/api/jogos/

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
