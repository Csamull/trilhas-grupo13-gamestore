from datetime import date
from decimal import Decimal

from rest_framework.test import APITestCase
from rest_framework import status

from .models import Cliente, Jogo, Pedido, Plataforma


class EntidadesAPITestCase(APITestCase):

    def setUp(self):
        self.plataforma = Plataforma.objects.create(
            nome="PS5",
            fabricante="Sony",
            tipo="console",
            ano_lancamento=2020,
        )

        self.cliente = Cliente.objects.create(
            nome="Cliente Teste",
            email="cliente@example.com",
            cpf="12345678901",
            telefone="98999999999",
        )

        self.jogo = Jogo.objects.create(
            titulo="God of War",
            plataforma=self.plataforma,
            genero="acao",
            preco=Decimal("200.00"),
            estoque=10,
            lancamento=date(2022, 11, 9),
        )

        self.pedido = Pedido.objects.create(
            cliente=self.cliente,
            status="aberto",
            forma_pagamento="pix",
            valor_total=Decimal("200.00"),
        )

        self.pedido.jogos.add(self.jogo)

    # CRUD de plataformas
    def test_crud_plataforma(self):
        url = "/api/plataformas/"

        dados = {
            "nome": "Xbox",
            "fabricante": "Microsoft",
            "tipo": "console",
            "ano_lancamento": 2020,
        }

        resposta = self.client.post(url, dados, format="json")
        self.assertEqual(resposta.status_code, 201)

        detalhe = f"{url}{resposta.data['id']}/"

        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.get(detalhe).status_code, 200)

        self.assertEqual(
            self.client.put(detalhe, dados, format="json").status_code,
            200,
        )

        resposta = self.client.patch(
            detalhe,
            {"nome": "Xbox Series X"},
            format="json",
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["nome"], "Xbox Series X")
        self.assertEqual(self.client.delete(detalhe).status_code, 204)

    # CRUD de clientes
    def test_crud_cliente(self):
        url = "/api/clientes/"

        dados = {
            "nome": "Novo Cliente",
            "email": "novo@example.com",
            "cpf": "98765432100",
            "telefone": "98988888888",
        }

        resposta = self.client.post(url, dados, format="json")
        self.assertEqual(resposta.status_code, 201)

        detalhe = f"{url}{resposta.data['id']}/"

        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.get(detalhe).status_code, 200)

        self.assertEqual(
            self.client.put(detalhe, dados, format="json").status_code,
            200,
        )

        resposta = self.client.patch(
            detalhe,
            {"nome": "Cliente Atualizado"},
            format="json",
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["nome"], "Cliente Atualizado")
        self.assertEqual(self.client.delete(detalhe).status_code, 204)

    # CRUD de pedidos
    def test_crud_pedido(self):
        url = "/api/pedidos/"

        dados = {
            "cliente": self.cliente.id,
            "jogos": [self.jogo.id],
            "status": "aberto",
            "forma_pagamento": "pix",
            "valor_total": "200.00",
        }

        resposta = self.client.post(url, dados, format="json")
        self.assertEqual(resposta.status_code, 201)

        detalhe = f"{url}{resposta.data['id']}/"

        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.get(detalhe).status_code, 200)

        self.assertEqual(
            self.client.put(detalhe, dados, format="json").status_code,
            200,
        )

        resposta = self.client.patch(
            detalhe,
            {"status": "pago"},
            format="json",
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["status"], "pago")
        self.assertEqual(self.client.delete(detalhe).status_code, 204)

    # Plataforma vinculada a jogos
    def test_exclusao_plataforma_protegida(self):
        resposta = self.client.delete(
            f"/api/plataformas/{self.plataforma.id}/"
        )

        self.assertEqual(resposta.status_code, 409)

    # Cliente vinculado a pedidos
    def test_exclusao_cliente_protegida(self):
        resposta = self.client.delete(
            f"/api/clientes/{self.cliente.id}/"
        )

        self.assertEqual(resposta.status_code, 409)

    # Jogo vinculado a pedidos
    def test_exclusao_jogo_protegida(self):
        resposta = self.client.delete(
            f"/api/jogos/{self.jogo.id}/"
        )

        self.assertEqual(resposta.status_code, 409)

    # Filtro de jogos pela FK de plataforma
    def test_filtro_jogo_plataforma_id(self):
        resposta = self.client.get(
            f"/api/jogos/?plataforma_id={self.plataforma.id}"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["count"], 1)

    # Filtro de plataformas por tipo
    def test_filtro_plataforma_tipo(self):
        resposta = self.client.get(
            "/api/plataformas/?tipo=console"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["count"], 1)

    # Filtro de clientes por CPF
    def test_filtro_cliente_cpf(self):
        resposta = self.client.get(
            f"/api/clientes/?cpf={self.cliente.cpf}"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["count"], 1)

    # Filtro de pedidos por cliente
    def test_filtro_pedido_cliente(self):
        resposta = self.client.get(
            f"/api/pedidos/?cliente={self.cliente.id}"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["count"], 1)

    # Filtro de pedidos por jogo
    def test_filtro_pedido_jogo(self):
        resposta = self.client.get(
            f"/api/pedidos/?jogo={self.jogo.id}"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["count"], 1)

    # Pedido com cliente inexistente
    def test_pedido_cliente_inexistente(self):
        resposta = self.client.post(
            "/api/pedidos/",
            {
                "cliente": 999999,
                "jogos": [self.jogo.id],
                "status": "aberto",
                "forma_pagamento": "pix",
                "valor_total": "200.00",
            },
            format="json",
        )

        self.assertEqual(resposta.status_code, 400)

    # Pedido com jogo inexistente
    def test_pedido_jogo_inexistente(self):
        resposta = self.client.post(
            "/api/pedidos/",
            {
                "cliente": self.cliente.id,
                "jogos": [999999],
                "status": "aberto",
                "forma_pagamento": "pix",
                "valor_total": "200.00",
            },
            format="json",
        )

        self.assertEqual(resposta.status_code, 400)

    # Pedido sem jogos
    def test_pedido_sem_jogos(self):
        resposta = self.client.post(
            "/api/pedidos/",
            {
                "cliente": self.cliente.id,
                "jogos": [],
                "status": "aberto",
                "forma_pagamento": "pix",
                "valor_total": "200.00",
            },
            format="json",
        )

        self.assertEqual(resposta.status_code, 400)

    # Filtro com identificador invalido
    def test_filtro_id_invalido(self):
        resposta = self.client.get(
            "/api/pedidos/?cliente=abc"
        )

        self.assertEqual(resposta.status_code, 400)